import os
import sys
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.db import query_db, execute_db
from services.translation_service import get_translations

auth_bp = Blueprint('auth', __name__)

def get_current_lang():
    return session.get('language', 'en')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    lang = get_current_lang()
    t = get_translations(lang)
    
    if 'user_id' in session:
        return redirect(url_for('dashboard.dashboard'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        if not email or not password:
            flash('Please enter both email and password.', 'danger')
            return render_template('login.html', t=t, lang=lang)

        user = query_db('SELECT * FROM users WHERE LOWER(email) = ?', (email,), one=True)
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_email'] = user['email']
            session['is_admin'] = bool(user['is_admin'])
            session['language'] = user['preferred_language'] or 'en'
            flash(f"Welcome back, {user['name']}!", 'success')
            return redirect(url_for('dashboard.dashboard'))
        else:
            flash('Invalid email address or password.', 'danger')

    return render_template('login.html', t=t, lang=lang)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    lang = get_current_lang()
    t = get_translations(lang)

    if 'user_id' in session:
        return redirect(url_for('dashboard.dashboard'))

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        pref_lang = request.form.get('preferred_language', 'en')

        errors = []
        if not name:
            errors.append('Name is required.')
        if not email or '@' not in email:
            errors.append('A valid email address is required.')
        if len(password) < 6:
            errors.append('Password must be at least 6 characters.')
        if password != confirm_password:
            errors.append('Passwords do not match.')

        if errors:
            for err in errors:
                flash(err, 'danger')
            return render_template('register.html', t=t, lang=lang, form_data=request.form)

        existing = query_db('SELECT id FROM users WHERE LOWER(email) = ?', (email,), one=True)
        if existing:
            flash('This email address is already registered. Please sign in.', 'warning')
            return render_template('register.html', t=t, lang=lang, form_data=request.form)

        user_id = execute_db("""
            INSERT INTO users (name, email, password_hash, preferred_language, is_admin)
            VALUES (?, ?, ?, ?, 0)
        """, (name, email, generate_password_hash(password), pref_lang))

        execute_db("""
            INSERT INTO user_preferences (user_id, language)
            VALUES (?, ?)
        """, (user_id, pref_lang))

        session['user_id'] = user_id
        session['user_name'] = name
        session['user_email'] = email
        session['is_admin'] = False
        session['language'] = pref_lang

        flash(f'Account created successfully! Welcome to FoodLens AI, {name}.', 'success')
        return redirect(url_for('dashboard.dashboard'))

    return render_template('register.html', t=t, lang=lang)

@auth_bp.route('/logout')
def logout():
    lang = get_current_lang()
    session.clear()
    session['language'] = lang
    flash('You have been signed out.', 'info')
    return redirect(url_for('home.index'))

@auth_bp.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        flash('Please log in to access your profile.', 'warning')
        return redirect(url_for('auth.login'))

    user = query_db('SELECT * FROM users WHERE id = ?', (session['user_id'],), one=True)
    lang = get_current_lang()
    t = get_translations(lang)

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        pref_lang = request.form.get('preferred_language', 'en')
        new_password = request.form.get('new_password', '').strip()

        if name:
            execute_db('UPDATE users SET name = ?, preferred_language = ? WHERE id = ?',
                       (name, pref_lang, session['user_id']))
            execute_db('UPDATE user_preferences SET language = ? WHERE user_id = ?',
                       (pref_lang, session['user_id']))
            session['user_name'] = name
            session['language'] = pref_lang

        if new_password:
            if len(new_password) >= 6:
                execute_db('UPDATE users SET password_hash = ? WHERE id = ?',
                           (generate_password_hash(new_password), session['user_id']))
                flash('Profile and password updated successfully!', 'success')
            else:
                flash('Password must be at least 6 characters long.', 'danger')
        else:
            flash('Profile updated successfully!', 'success')

        return redirect(url_for('auth.profile'))

    return render_template('profile.html', t=t, lang=lang, user=user)

@auth_bp.route('/set-language/<target_lang>')
def set_language(target_lang):
    if target_lang in ('en', 'ta', 'hi'):
        session['language'] = target_lang
        if 'user_id' in session:
            execute_db('UPDATE users SET preferred_language = ? WHERE id = ?',
                       (target_lang, session['user_id']))
            execute_db('UPDATE user_preferences SET language = ? WHERE user_id = ?',
                       (target_lang, session['user_id']))

    # Redirect back to previous page or home
    referer = request.referrer
    if referer and request.host in referer:
        return redirect(referer)
    return redirect(url_for('home.index'))

@auth_bp.route('/delete-account', methods=['POST'])
def delete_account():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    uid = session['user_id']
    execute_db('DELETE FROM food_analysis_history WHERE user_id = ?', (uid,))
    execute_db('DELETE FROM favorites WHERE user_id = ?', (uid,))
    execute_db('DELETE FROM food_logs WHERE user_id = ?', (uid,))
    execute_db('DELETE FROM user_preferences WHERE user_id = ?', (uid,))
    execute_db('DELETE FROM users WHERE id = ?', (uid,))

    session.clear()
    flash('Your account and all associated personal data have been completely deleted.', 'info')
    return redirect(url_for('home.index'))

