import os
import sys
from flask import Blueprint, render_template, session, redirect, url_for, flash

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.db import query_db
from services.translation_service import get_translations

dashboard_bp = Blueprint('dashboard', __name__)

def get_current_lang():
    return session.get('language', 'en')

@dashboard_bp.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Please sign in to view your dashboard.', 'info')
        return redirect(url_for('auth.login'))

    uid = session['user_id']
    lang = get_current_lang()
    t = get_translations(lang)

    user = query_db('SELECT * FROM users WHERE id = ?', (uid,), one=True)

    # 1. Recent scan history (last 5)
    recent_scans = query_db("""
        SELECT h.*, f.name_ta, f.name_hi
        FROM food_analysis_history h
        LEFT JOIN foods f ON h.food_id = f.id
        WHERE h.user_id = ?
        ORDER BY h.analyzed_at DESC
        LIMIT 5
    """, (uid,))

    # 2. Favorites (up to 4)
    favorites = query_db("""
        SELECT f.*, fc.name_en AS category_name
        FROM foods f
        JOIN favorites fav ON f.id = fav.food_id
        LEFT JOIN food_categories fc ON f.category_id = fc.id
        WHERE fav.user_id = ?
        ORDER BY fav.added_at DESC
        LIMIT 4
    """, (uid,))

    # 3. Today's Food Logs
    today_logs = query_db("""
        SELECT * FROM food_logs
        WHERE user_id = ? AND log_date = date('now')
        ORDER BY logged_at DESC
    """, (uid,))

    # Aggregate stats
    total_scans = query_db("SELECT COUNT(*) AS cnt FROM food_analysis_history WHERE user_id = ?", (uid,), one=True)['cnt']
    total_favorites = query_db("SELECT COUNT(*) AS cnt FROM favorites WHERE user_id = ?", (uid,), one=True)['cnt']
    today_calories = round(sum(item['calories'] or 0 for item in today_logs), 1)
    today_items_count = len(today_logs)

    # 4. Weekly Log Activity (Past 7 days)
    weekly_logs = query_db("""
        SELECT log_date, COUNT(*) as meal_count, SUM(calories) as total_cals
        FROM food_logs
        WHERE user_id = ? AND log_date >= date('now', '-6 days')
        GROUP BY log_date
        ORDER BY log_date ASC
    """, (uid,))

    # 5. Food Category Breakdown (for Doughnut chart)
    category_counts = query_db("""
        SELECT fc.name_en as cat_name, COUNT(*) as item_count
        FROM food_logs fl
        JOIN foods f ON fl.food_id = f.id
        JOIN food_categories fc ON f.category_id = fc.id
        WHERE fl.user_id = ?
        GROUP BY fc.name_en
        ORDER BY item_count DESC
    """, (uid,))

    # If no logs exist, also check categories from history
    if not category_counts:
        category_counts = query_db("""
            SELECT fc.name_en as cat_name, COUNT(*) as item_count
            FROM food_analysis_history h
            JOIN foods f ON h.food_id = f.id
            JOIN food_categories fc ON f.category_id = fc.id
            WHERE h.user_id = ?
            GROUP BY fc.name_en
            ORDER BY item_count DESC
        """, (uid,))

    return render_template('dashboard.html', t=t, lang=lang,
                           user=user,
                           recent_scans=recent_scans,
                           favorites=favorites,
                           today_logs=today_logs,
                           total_scans=total_scans,
                           total_favorites=total_favorites,
                           today_calories=today_calories,
                           today_items_count=today_items_count,
                           weekly_logs=list(weekly_logs),
                           category_counts=list(category_counts))

