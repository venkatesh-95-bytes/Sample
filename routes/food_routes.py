import os
import sys
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from werkzeug.utils import secure_filename

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config
from database.db import query_db, execute_db
from services.ai_food_recognition import analyze_food_image
from services.nutrition_service import (
    get_nutrition_for_portion, search_foods, get_food_by_id,
    find_best_match_for_name, get_all_categories
)
from services.food_comparison import compare_foods
from services.translation_service import get_translations

food_bp = Blueprint('food', __name__)

def get_current_lang():
    return session.get('language', 'en')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

# 1. SCANNER PAGE
@food_bp.route('/scanner')
def scanner():
    lang = get_current_lang()
    t = get_translations(lang)
    return render_template('scanner.html', t=t, lang=lang)

# 2. IMAGE ANALYSIS ENDPOINT (AJAX)
@food_bp.route('/analyze', methods=['POST'])
def analyze():
    lang = get_current_lang()
    t = get_translations(lang)

    if 'image' not in request.files:
        return jsonify({'success': False, 'error': 'No image file uploaded.'}), 400

    file = request.files['image']
    if not file or file.filename == '':
        return jsonify({'success': False, 'error': 'No image selected.'}), 400

    if not allowed_file(file.filename):
        return jsonify({
            'success': False,
            'error': f"Unsupported image format. Please use {', '.join(Config.ALLOWED_EXTENSIONS).upper()}."
        }), 400

    # Ensure uploads directory exists
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
    clean_name = secure_filename(file.filename)
    unique_filename = f"{uuid.uuid4().hex[:12]}_{clean_name}"
    filepath = os.path.join(Config.UPLOAD_FOLDER, unique_filename)
    file.save(filepath)

    # Call AI recognition service
    ai_result = analyze_food_image(filepath)

    matched_food = None
    alternatives_data = []

    if ai_result.get('success') and ai_result.get('is_food') and ai_result.get('food_name'):
        matched_row = find_best_match_for_name(ai_result['food_name'])
        if matched_row:
            matched_food = dict(matched_row)
            matched_food['nutrition'] = get_nutrition_for_portion(matched_food, 'medium')

        # Lookup alternatives
        for alt_name in ai_result.get('alternatives', []):
            alt_row = find_best_match_for_name(alt_name)
            if alt_row and (not matched_food or alt_row['id'] != matched_food['id']):
                alt_dict = dict(alt_row)
                if not any(a['id'] == alt_dict['id'] for a in alternatives_data):
                    alternatives_data.append(alt_dict)

    # Automatically save to user analysis history if logged in and matched
    if 'user_id' in session and matched_food:
        try:
            nutr = matched_food['nutrition']
            execute_db("""
                INSERT INTO food_analysis_history
                (user_id, food_id, food_name, image_path, recognition_confidence,
                 portion_size, calories, protein, carbohydrates, fat, fiber, sugar)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                session['user_id'],
                matched_food['id'],
                matched_food['name_en'],
                unique_filename,
                ai_result.get('confidence', 0.90),
                'medium',
                nutr['calories'],
                nutr['protein'],
                nutr['carbohydrates'],
                nutr['fat'],
                nutr['fiber'],
                nutr['sugar']
            ))
        except Exception:
            pass

    return jsonify({
        'success': True,
        'image_url': url_for('static', filename=f"uploads/{unique_filename}"),
        'ai_result': ai_result,
        'matched_food': matched_food,
        'alternatives': alternatives_data
    })

# 3. DETAILED NUTRITION PAGE
@food_bp.route('/nutrition/<int:food_id>')
def nutrition_detail(food_id):
    lang = get_current_lang()
    t = get_translations(lang)
    portion = request.args.get('portion', 'medium').lower()
    custom_g = request.args.get('grams', None)

    food = get_food_by_id(food_id)
    if not food:
        flash('Food item not found.', 'warning')
        return redirect(url_for('food.explorer'))

    food_dict = dict(food)
    nutrition = get_nutrition_for_portion(food_dict, portion, float(custom_g) if custom_g else None)

    is_favorited = False
    if 'user_id' in session:
        fav = query_db('SELECT id FROM favorites WHERE user_id = ? AND food_id = ?',
                       (session['user_id'], food_id), one=True)
        is_favorited = bool(fav)

    # Related foods from the same category
    related_foods = query_db("""
        SELECT f.*, fc.name_en AS category_name
        FROM foods f
        JOIN food_categories fc ON f.category_id = fc.id
        WHERE f.category_id = ? AND f.id != ?
        LIMIT 4
    """, (food_dict['category_id'], food_id))

    return render_template('food_details.html', t=t, lang=lang,
                           food=food_dict,
                           nutrition=nutrition,
                           current_portion=portion,
                           custom_grams=custom_g,
                           is_favorited=is_favorited,
                           related_foods=related_foods)

# 4. FOOD EXPLORER PAGE
@food_bp.route('/explorer')
def explorer():
    lang = get_current_lang()
    t = get_translations(lang)

    q = request.args.get('q', '').strip()
    category = request.args.get('category', '').strip()
    veg_filter = request.args.get('veg', '').strip()

    is_veg = None
    if veg_filter == '1':
        is_veg = True
    elif veg_filter == '0':
        is_veg = False

    categories = get_all_categories()
    foods = search_foods(q, category_name=category if category else None, is_vegetarian=is_veg, limit=100)

    return render_template('explorer.html', t=t, lang=lang,
                           foods=foods,
                           categories=categories,
                           query=q,
                           selected_category=category,
                           veg_filter=veg_filter)

# 5. TAMIL FOOD LIBRARY
@food_bp.route('/tamil-foods')
def tamil_foods():
    lang = get_current_lang()
    t = get_translations(lang)

    traditional_foods = query_db("""
        SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi
        FROM foods f
        JOIN food_categories fc ON f.category_id = fc.id
        WHERE fc.name_en = 'Traditional Tamil'
        ORDER BY f.name_en ASC
    """)

    breakfast_foods = query_db("""
        SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi
        FROM foods f
        JOIN food_categories fc ON f.category_id = fc.id
        WHERE fc.name_en = 'Breakfast'
        ORDER BY f.name_en ASC
    """)

    rice_dishes = query_db("""
        SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi
        FROM foods f
        JOIN food_categories fc ON f.category_id = fc.id
        WHERE fc.name_en = 'Rice Dishes'
        ORDER BY f.name_en ASC
    """)

    return render_template('tamil_food_library.html', t=t, lang=lang,
                           traditional_foods=traditional_foods,
                           breakfast_foods=breakfast_foods,
                           rice_dishes=rice_dishes)

# 6. FOOD COMPARISON
@food_bp.route('/comparison', methods=['GET', 'POST'])
def comparison():
    lang = get_current_lang()
    t = get_translations(lang)

    food1_id = request.args.get('food1') or request.form.get('food1')
    food2_id = request.args.get('food2') or request.form.get('food2')

    food1 = None
    food2 = None
    comparison_data = None

    if food1_id:
        f1_row = get_food_by_id(int(food1_id))
        if f1_row:
            food1 = dict(f1_row)
    if food2_id:
        f2_row = get_food_by_id(int(food2_id))
        if f2_row:
            food2 = dict(f2_row)

    if food1 and food2:
        comparison_data = compare_foods(food1, food2)

    all_foods = query_db("SELECT id, name_en, name_ta, name_hi, calories FROM foods ORDER BY name_en ASC")

    return render_template('comparison.html', t=t, lang=lang,
                           food1=food1,
                           food2=food2,
                           comparison=comparison_data,
                           all_foods=all_foods)

# 7. FAVORITES
@food_bp.route('/favorites')
def favorites():
    if 'user_id' not in session:
        flash('Please sign in to view your saved favorites.', 'info')
        return redirect(url_for('auth.login'))

    lang = get_current_lang()
    t = get_translations(lang)

    saved_foods = query_db("""
        SELECT f.*, fc.name_en AS category_name, fav.added_at
        FROM foods f
        JOIN favorites fav ON f.id = fav.food_id
        LEFT JOIN food_categories fc ON f.category_id = fc.id
        WHERE fav.user_id = ?
        ORDER BY fav.added_at DESC
    """, (session['user_id'],))

    return render_template('favorites.html', t=t, lang=lang, foods=saved_foods)

@food_bp.route('/favorites/toggle', methods=['POST'])
def toggle_favorite():
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Sign in required to save favorites.'}), 401

    data = request.get_json(silent=True) or request.form
    food_id = data.get('food_id')
    if not food_id:
        return jsonify({'success': False, 'error': 'Missing food_id'}), 400

    existing = query_db('SELECT id FROM favorites WHERE user_id = ? AND food_id = ?',
                        (session['user_id'], int(food_id)), one=True)
    if existing:
        execute_db('DELETE FROM favorites WHERE id = ?', (existing['id'],))
        return jsonify({'success': True, 'favorited': False})
    else:
        execute_db('INSERT INTO favorites (user_id, food_id) VALUES (?, ?)',
                   (session['user_id'], int(food_id)))
        return jsonify({'success': True, 'favorited': True})

# 8. DAILY FOOD LOG
@food_bp.route('/food-log')
def food_log():
    if 'user_id' not in session:
        flash('Please sign in to track your meals.', 'info')
        return redirect(url_for('auth.login'))

    lang = get_current_lang()
    t = get_translations(lang)

    selected_date = request.args.get('date', '').strip()
    if selected_date:
        logs = query_db("""
            SELECT * FROM food_logs
            WHERE user_id = ? AND log_date = ?
            ORDER BY logged_at DESC
        """, (session['user_id'], selected_date))
    else:
        logs = query_db("""
            SELECT * FROM food_logs
            WHERE user_id = ? AND log_date = date('now')
            ORDER BY logged_at DESC
        """, (session['user_id'],))

    # Calculate daily totals
    total_cals = round(sum(item['calories'] or 0 for item in logs), 1)
    total_protein = round(sum(item['protein'] or 0 for item in logs), 1)
    total_carbs = round(sum(item['carbohydrates'] or 0 for item in logs), 1)
    total_fat = round(sum(item['fat'] or 0 for item in logs), 1)
    total_fiber = round(sum(item['fiber'] or 0 for item in logs), 1)

    return render_template('food_log.html', t=t, lang=lang,
                           logs=logs,
                           selected_date=selected_date,
                           totals={
                               'calories': total_cals,
                               'protein': total_protein,
                               'carbohydrates': total_carbs,
                               'fat': total_fat,
                               'fiber': total_fiber
                           })

@food_bp.route('/log/add', methods=['POST'])
def add_to_log():
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Please log in to record foods.'}), 401

    data = request.get_json(silent=True) or request.form
    food_id = data.get('food_id')
    portion = data.get('portion', 'medium')
    custom_g = data.get('grams')

    food = get_food_by_id(int(food_id)) if food_id else None
    if not food:
        return jsonify({'success': False, 'error': 'Food item not found.'}), 404

    nutr = get_nutrition_for_portion(dict(food), portion, float(custom_g) if custom_g else None)

    execute_db("""
        INSERT INTO food_logs
        (user_id, food_id, food_name, portion_size, portion_multiplier,
         calories, protein, carbohydrates, fat, fiber, sugar, log_date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, date('now'))
    """, (
        session['user_id'],
        food['id'],
        food['name_en'],
        portion,
        nutr['multiplier'],
        nutr['calories'],
        nutr['protein'],
        nutr['carbohydrates'],
        nutr['fat'],
        nutr['fiber'],
        nutr['sugar']
    ))

    return jsonify({'success': True, 'message': f"Added {food['name_en']} to your food log!"})

@food_bp.route('/log/delete/<int:log_id>', methods=['POST'])
def delete_log(log_id):
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401

    execute_db('DELETE FROM food_logs WHERE id = ? AND user_id = ?', (log_id, session['user_id']))
    return jsonify({'success': True})

# 9. AUTOCOMPLETE API
@food_bp.route('/api/search')
def api_search():
    q = request.args.get('q', '').strip()
    if len(q) < 1:
        return jsonify([])

    results = search_foods(q, limit=10)
    out = []
    for r in results:
        r_dict = dict(r)
        out.append({
            'id': r_dict['id'],
            'name_en': r_dict['name_en'],
            'name_ta': r_dict.get('name_ta', ''),
            'name_hi': r_dict.get('name_hi', ''),
            'category': r_dict.get('category_name', ''),
            'calories': r_dict.get('calories', 0),
            'is_vegetarian': r_dict.get('is_vegetarian', 1)
        })
    return jsonify(out)
