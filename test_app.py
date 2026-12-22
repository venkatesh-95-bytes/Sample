import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from app import app
from database.db import query_db, init_db
from database.seed_data import seed_database
from services.nutrition_service import get_nutrition_for_portion, search_foods
from services.food_comparison import compare_foods

class TestFoodLensAI(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        self.client = app.test_client()
        seed_database()

    def test_01_homepage(self):
        res = self.client.get('/')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'FoodLens', res.data)
        self.assertIn(b'Discover', res.data)

    def test_02_scanner_page(self):
        res = self.client.get('/scanner')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Food', res.data)

    def test_03_explorer_page(self):
        res = self.client.get('/explorer')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Explorer', res.data)

    def test_04_tamil_foods_page(self):
        res = self.client.get('/tamil-foods')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Tamil', res.data)

    def test_05_nutrition_detail_page(self):
        # Food ID 1 should exist
        res = self.client.get('/nutrition/1?portion=medium')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Calories', res.data)

        # Portion adjustment
        res_large = self.client.get('/nutrition/1?portion=large')
        self.assertEqual(res_large.status_code, 200)

    def test_06_comparison_page(self):
        res = self.client.get('/comparison?food1=1&food2=2')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Comparison', res.data)

    def test_07_language_switching(self):
        # Switch to Tamil
        res = self.client.get('/set-language/ta', follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn('தமிழ்'.encode('utf-8'), res.data)

        # Switch to Hindi
        res = self.client.get('/set-language/hi', follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn('हिंदी'.encode('utf-8'), res.data)

        # Switch to English
        res = self.client.get('/set-language/en', follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'FoodLens', res.data)

    def test_08_search_api(self):
        # Search English
        res = self.client.get('/api/search?q=dosa')
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(len(data) > 0)
        self.assertTrue(any('Dosa' in item['name_en'] for item in data))

        # Search Tamil
        res_ta = self.client.get('/api/search?q=தோசை')
        self.assertEqual(res_ta.status_code, 200)
        data_ta = res_ta.get_json()
        self.assertTrue(len(data_ta) > 0)

    def test_09_auth_registration_and_login(self):
        import time
        email = f'student_{int(time.time()*1000)}@foodlens.ai'
        # Register new student
        res = self.client.post('/register', data={
            'name': 'Test Student',
            'email': email,
            'password': 'password123',
            'confirm_password': 'password123',
            'preferred_language': 'ta'
        }, follow_redirects=True)
        self.assertEqual(res.status_code, 200)

        # View dashboard as logged in user
        res_dash = self.client.get('/dashboard')
        self.assertEqual(res_dash.status_code, 200)
        self.assertIn(b'Test Student', res_dash.data)

        # Logout
        res_logout = self.client.get('/logout', follow_redirects=True)
        self.assertEqual(res_logout.status_code, 200)

    def test_10_admin_operations(self):
        # Login as Admin
        res_login = self.client.post('/login', data={
            'email': 'admin@foodlens.ai',
            'password': 'admin123'
        }, follow_redirects=True)
        self.assertEqual(res_login.status_code, 200)

        # Access admin dashboard
        res_admin = self.client.get('/admin/')
        self.assertEqual(res_admin.status_code, 200)
        self.assertIn(b'Administrator Area', res_admin.data)

        # Access food list
        res_foods = self.client.get('/admin/foods')
        self.assertEqual(res_foods.status_code, 200)

    def test_11_portion_calculation_service(self):
        dummy_food = {
            'serving_size_g': 100,
            'calories': 200,
            'protein': 10,
            'carbohydrates': 30,
            'fat': 5,
            'fiber': 2,
            'sugar': 1
        }
        nutr_med = get_nutrition_for_portion(dummy_food, 'medium')
        self.assertEqual(nutr_med['calories'], 200.0)
        self.assertEqual(nutr_med['protein'], 10.0)

        nutr_large = get_nutrition_for_portion(dummy_food, 'large')
        self.assertEqual(nutr_large['calories'], 300.0)
        self.assertEqual(nutr_large['protein'], 15.0)

        nutr_custom = get_nutrition_for_portion(dummy_food, 'custom', custom_grams=150)
        self.assertEqual(nutr_custom['calories'], 300.0)

    def test_12_food_comparison_service(self):
        food_a = {'name_en': 'Idli', 'calories': 134, 'protein': 3.9, 'carbohydrates': 26, 'fat': 0.5, 'fiber': 0.5, 'sugar': 0.2}
        food_b = {'name_en': 'Dosa', 'calories': 168, 'protein': 3.9, 'carbohydrates': 32, 'fat': 3.7, 'fiber': 0.6, 'sugar': 0.3}
        comp = compare_foods(food_a, food_b)
        self.assertIn('calories', comp['metrics'])
        self.assertEqual(comp['metrics']['calories']['higher'], 'food2')

    def test_13_favorites_and_logs(self):
        # Login as student
        import time
        email = f'user_{int(time.time()*1000)}@foodlens.ai'
        self.client.post('/register', data={
            'name': 'Logging Student',
            'email': email,
            'password': 'password123',
            'confirm_password': 'password123',
            'preferred_language': 'en'
        }, follow_redirects=True)

        # Toggle favorite
        res_fav = self.client.post('/favorites/toggle', json={'food_id': 1})
        self.assertEqual(res_fav.status_code, 200)
        self.assertTrue(res_fav.get_json()['favorited'])

        # Check favorites page
        res_fav_page = self.client.get('/favorites')
        self.assertEqual(res_fav_page.status_code, 200)
        self.assertIn(b'Idli', res_fav_page.data)

        # Add to food log
        res_log = self.client.post('/log/add', json={'food_id': 1, 'portion': 'medium'})
        self.assertEqual(res_log.status_code, 200)
        self.assertTrue(res_log.get_json()['success'])

        # View food log page
        res_log_page = self.client.get('/food-log')
        self.assertEqual(res_log_page.status_code, 200)

    def test_14_admin_crud_food(self):
        # Login as admin
        self.client.post('/login', data={'email': 'admin@foodlens.ai', 'password': 'admin123'}, follow_redirects=True)

        # Add new food
        res_add = self.client.post('/admin/foods/add', data={
            'name_en': 'Kambu Dosa',
            'name_ta': 'கம்பு தோசை',
            'name_hi': 'बाजरा डोसा',
            'category_id': 1,
            'description_en': 'Healthy pearl millet dosa',
            'description_ta': 'ஆரோக்கியமான கம்பு தோசை',
            'is_vegetarian': '1',
            'serving_size_g': '120',
            'serving_description': '1 medium dosa',
            'calories': '165',
            'protein': '5.2',
            'carbohydrates': '31.0',
            'fat': '2.5',
            'fiber': '3.8',
            'sugar': '0.5'
        }, follow_redirects=True)
        self.assertEqual(res_add.status_code, 200)
        self.assertIn(b'Kambu Dosa', res_add.data)

        # Query added food
        added = query_db("SELECT id FROM foods WHERE name_en = 'Kambu Dosa'", one=True)
        self.assertIsNotNone(added)
        food_id = added['id']

        # Edit food
        res_edit = self.client.post(f'/admin/foods/edit/{food_id}', data={
            'name_en': 'Kambu Dosa Special',
            'name_ta': 'கம்பு தோசை ஸ்பெஷல்',
            'category_id': 1,
            'is_vegetarian': '1',
            'serving_size_g': '130',
            'serving_description': '1 large dosa',
            'calories': '180',
            'protein': '6.0',
            'carbohydrates': '34.0',
            'fat': '3.0',
            'fiber': '4.0',
            'sugar': '0.5'
        }, follow_redirects=True)
        self.assertEqual(res_edit.status_code, 200)
        self.assertIn(b'Kambu Dosa Special', res_edit.data)

        # Delete food
        res_del = self.client.post(f'/admin/foods/delete/{food_id}', follow_redirects=True)
        self.assertEqual(res_del.status_code, 200)
        deleted = query_db(f"SELECT id FROM foods WHERE id = {food_id}", one=True)
        self.assertIsNone(deleted)

    def test_15_image_analyze_endpoint(self):
        import io
        from PIL import Image

        # Create a small in-memory test image
        img = Image.new('RGB', (100, 100), color='green')
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='JPEG')
        img_bytes.seek(0)

        res = self.client.post('/analyze', data={
            'image': (img_bytes, 'test_plate.jpg')
        }, content_type='multipart/form-data')

        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data['success'])
        self.assertIn('image_url', data)
        self.assertIn('ai_result', data)

if __name__ == '__main__':
    unittest.main()
