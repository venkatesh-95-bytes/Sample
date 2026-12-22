import os
import sys
from flask import Blueprint, render_template, request, session, redirect, url_for, flash, jsonify

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.db import query_db, execute_db
from services.translation_service import get_translations

history_bp = Blueprint('history', __name__)

def get_current_lang():
    return session.get('language', 'en')

@history_bp.route('/history')
def history():
    if 'user_id' not in session:
        flash('Please sign in to view your scan history.', 'info')
        return redirect(url_for('auth.login'))

    uid = session['user_id']
    lang = get_current_lang()
    t = get_translations(lang)

    date_filter = request.args.get('date', '').strip()
    search_query = request.args.get('q', '').strip()

    sql = """
        SELECT h.*, f.name_ta, f.name_hi, f.serving_description
        FROM food_analysis_history h
        LEFT JOIN foods f ON h.food_id = f.id
        WHERE h.user_id = ?
    """
    params = [uid]

    if date_filter:
        sql += " AND date(h.analyzed_at) = ?"
        params.append(date_filter)

    if search_query:
        sql += " AND (h.food_name LIKE ? OR f.name_ta LIKE ? OR f.name_hi LIKE ?)"
        term = f"%{search_query}%"
        params.extend([term, term, term])

    sql += " ORDER BY h.analyzed_at DESC LIMIT 100"
    records = query_db(sql, params)

    return render_template('history.html', t=t, lang=lang,
                           records=records,
                           date_filter=date_filter,
                           search_query=search_query)

@history_bp.route('/history/delete/<int:record_id>', methods=['POST'])
def delete_record(record_id):
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401

    execute_db("""
        DELETE FROM food_analysis_history
        WHERE id = ? AND user_id = ?
    """, (record_id, session['user_id']))

    return jsonify({'success': True})

@history_bp.route('/history/clear', methods=['POST'])
def clear_history():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    execute_db("DELETE FROM food_analysis_history WHERE user_id = ?", (session['user_id'],))
    flash('All food scan history cleared successfully.', 'info')
    return redirect(url_for('history.history'))

