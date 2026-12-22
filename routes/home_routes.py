import os
import sys
from flask import Blueprint, render_template, session

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.db import query_db
from services.translation_service import get_translations

home_bp = Blueprint('home', __name__)

def get_current_lang():
    return session.get('language', 'en')

@home_bp.route('/')
def index():
    lang = get_current_lang()
    t = get_translations(lang)

    # Fetch popular Tamil/Indian foods for the homepage showcase
    popular_foods = query_db("""
        SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi
        FROM foods f
        JOIN food_categories fc ON f.category_id = fc.id
        WHERE f.name_en IN ('Masala Dosa', 'Idli', 'Pongal', 'Medu Vada', 'Chicken Biryani', 'Curd Rice', 'Kambu Koozh', 'Payasam')
        ORDER BY f.id ASC
    """)

    # If the specific ones aren't all present, grab first 8 foods
    if not popular_foods or len(popular_foods) < 4:
        popular_foods = query_db("""
            SELECT f.*, fc.name_en AS category_name, fc.name_ta AS category_name_ta, fc.name_hi AS category_name_hi
            FROM foods f
            JOIN food_categories fc ON f.category_id = fc.id
            LIMIT 8
        """)

    categories = query_db("SELECT * FROM food_categories ORDER BY id ASC")
    
    total_foods_count = query_db("SELECT COUNT(*) AS cnt FROM foods", one=True)['cnt']

    return render_template('index.html', t=t, lang=lang,
                           popular_foods=popular_foods,
                           categories=categories,
                           total_foods=total_foods_count)

@home_bp.route('/about')
def about():
    lang = get_current_lang()
    t = get_translations(lang)
    return render_template('about.html', t=t, lang=lang)

@home_bp.route('/contact')
def contact():
    lang = get_current_lang()
    t = get_translations(lang)
    return render_template('contact.html', t=t, lang=lang)

