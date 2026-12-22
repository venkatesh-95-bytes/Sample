import os
import sys
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.db import query_db, execute_db
from services.translation_service import get_translations

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def require_admin():
    return 'user_id' in session and session.get('is_admin') is True

@admin_bp.before_request
def admin_guard():
    if not require_admin():
        flash('Administrator privileges are required to access this area.', 'danger')
        return redirect(url_for('auth.login'))

@admin_bp.route('/')
def dashboard():
    lang = session.get('language', 'en')
    t = get_translations(lang)

    total_foods = query_db("SELECT COUNT(*) AS cnt FROM foods", one=True)['cnt']
    total_users = query_db("SELECT COUNT(*) AS cnt FROM users WHERE is_admin = 0", one=True)['cnt']
    total_scans = query_db("SELECT COUNT(*) AS cnt FROM food_analysis_history", one=True)['cnt']
    total_categories = query_db("SELECT COUNT(*) AS cnt FROM food_categories", one=True)['cnt']

    categories = query_db("""
        SELECT fc.*, COUNT(f.id) AS food_count
        FROM food_categories fc
        LEFT JOIN foods f ON fc.id = f.category_id
        GROUP BY fc.id
        ORDER BY food_count DESC
    """)

    recent_users = query_db("SELECT id, name, email, preferred_language, created_at FROM users ORDER BY created_at DESC LIMIT 5")

    return render_template('admin/dashboard.html', t=t, lang=lang,
                           total_foods=total_foods,
                           total_users=total_users,
                           total_scans=total_scans,
                           total_categories=total_categories,
                           categories=categories,
                           recent_users=recent_users)

@admin_bp.route('/foods')
def food_list():
    lang = session.get('language', 'en')
    t = get_translations(lang)

    q = request.args.get('q', '').strip()
    cat_id = request.args.get('category_id', '').strip()

    sql = """
        SELECT f.*, fc.name_en AS cat_name
        FROM foods f
        LEFT JOIN food_categories fc ON f.category_id = fc.id
        WHERE 1=1
    """
    params = []

    if q:
        sql += " AND (f.name_en LIKE ? OR f.name_ta LIKE ? OR f.name_hi LIKE ?)"
        term = f"%{q}%"
        params.extend([term, term, term])

    if cat_id:
        sql += " AND f.category_id = ?"
        params.append(cat_id)

    sql += " ORDER BY f.id DESC"
    foods = query_db(sql, params)
    categories = query_db("SELECT * FROM food_categories ORDER BY name_en ASC")

    return render_template('admin/food_list.html', t=t, lang=lang,
                           foods=foods, categories=categories,
                           query=q, selected_category=cat_id)

@admin_bp.route('/foods/add', methods=['GET', 'POST'])
def add_food():
    lang = session.get('language', 'en')
    t = get_translations(lang)
    categories = query_db("SELECT * FROM food_categories ORDER BY name_en ASC")

    if request.method == 'POST':
        name_en = request.form.get('name_en', '').strip()
        name_ta = request.form.get('name_ta', '').strip()
        name_hi = request.form.get('name_hi', '').strip()
        category_id = request.form.get('category_id')
        description_en = request.form.get('description_en', '').strip()
        description_ta = request.form.get('description_ta', '').strip()
        description_hi = request.form.get('description_hi', '').strip()
        is_veg = 1 if request.form.get('is_vegetarian') == '1' else 0
        serving_size_g = float(request.form.get('serving_size_g') or 100)
        serving_description = request.form.get('serving_description', '1 medium serving').strip()
        ingredients_en = request.form.get('ingredients_en', '').strip()
        ingredients_ta = request.form.get('ingredients_ta', '').strip()
        calories = float(request.form.get('calories') or 0)
        protein = float(request.form.get('protein') or 0)
        carbohydrates = float(request.form.get('carbohydrates') or 0)
        fat = float(request.form.get('fat') or 0)
        fiber = float(request.form.get('fiber') or 0)
        sugar = float(request.form.get('sugar') or 0)

        if not name_en or not category_id:
            flash('English name and Category are required.', 'danger')
            return render_template('admin/food_form.html', t=t, lang=lang, categories=categories, food=None)

        execute_db("""
            INSERT INTO foods (name_en, name_ta, name_hi, category_id,
                               description_en, description_ta, description_hi,
                               is_vegetarian, serving_size_g, serving_description,
                               ingredients_en, ingredients_ta,
                               calories, protein, carbohydrates, fat, fiber, sugar)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (name_en, name_ta, name_hi, category_id,
              description_en, description_ta, description_hi,
              is_veg, serving_size_g, serving_description,
              ingredients_en, ingredients_ta,
              calories, protein, carbohydrates, fat, fiber, sugar))

        flash(f"Successfully added '{name_en}' to the food database!", 'success')
        return redirect(url_for('admin.food_list'))

    return render_template('admin/food_form.html', t=t, lang=lang, categories=categories, food=None)

@admin_bp.route('/foods/edit/<int:food_id>', methods=['GET', 'POST'])
def edit_food(food_id):
    lang = session.get('language', 'en')
    t = get_translations(lang)
    food = query_db("SELECT * FROM foods WHERE id = ?", (food_id,), one=True)
    if not food:
        flash('Food item not found.', 'warning')
        return redirect(url_for('admin.food_list'))

    categories = query_db("SELECT * FROM food_categories ORDER BY name_en ASC")

    if request.method == 'POST':
        name_en = request.form.get('name_en', '').strip()
        name_ta = request.form.get('name_ta', '').strip()
        name_hi = request.form.get('name_hi', '').strip()
        category_id = request.form.get('category_id')
        description_en = request.form.get('description_en', '').strip()
        description_ta = request.form.get('description_ta', '').strip()
        description_hi = request.form.get('description_hi', '').strip()
        is_veg = 1 if request.form.get('is_vegetarian') == '1' else 0
        serving_size_g = float(request.form.get('serving_size_g') or 100)
        serving_description = request.form.get('serving_description', '1 medium serving').strip()
        ingredients_en = request.form.get('ingredients_en', '').strip()
        ingredients_ta = request.form.get('ingredients_ta', '').strip()
        calories = float(request.form.get('calories') or 0)
        protein = float(request.form.get('protein') or 0)
        carbohydrates = float(request.form.get('carbohydrates') or 0)
        fat = float(request.form.get('fat') or 0)
        fiber = float(request.form.get('fiber') or 0)
        sugar = float(request.form.get('sugar') or 0)

        execute_db("""
            UPDATE foods SET
                name_en = ?, name_ta = ?, name_hi = ?, category_id = ?,
                description_en = ?, description_ta = ?, description_hi = ?,
                is_vegetarian = ?, serving_size_g = ?, serving_description = ?,
                ingredients_en = ?, ingredients_ta = ?,
                calories = ?, protein = ?, carbohydrates = ?, fat = ?, fiber = ?, sugar = ?
            WHERE id = ?
        """, (name_en, name_ta, name_hi, category_id,
              description_en, description_ta, description_hi,
              is_veg, serving_size_g, serving_description,
              ingredients_en, ingredients_ta,
              calories, protein, carbohydrates, fat, fiber, sugar, food_id))

        flash(f"Updated '{name_en}' successfully!", 'success')
        return redirect(url_for('admin.food_list'))

    return render_template('admin/food_form.html', t=t, lang=lang, categories=categories, food=dict(food))

@admin_bp.route('/foods/delete/<int:food_id>', methods=['POST'])
def delete_food(food_id):
    execute_db("DELETE FROM favorites WHERE food_id = ?", (food_id,))
    execute_db("DELETE FROM food_analysis_history WHERE food_id = ?", (food_id,))
    execute_db("DELETE FROM food_logs WHERE food_id = ?", (food_id,))
    execute_db("DELETE FROM foods WHERE id = ?", (food_id,))
    flash('Food item deleted from database.', 'info')
    return redirect(url_for('admin.food_list'))

