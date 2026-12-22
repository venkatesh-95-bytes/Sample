import os
from flask import Flask, session
from config import config

def create_app():
    app = Flask(__name__)
    env = os.environ.get('FLASK_ENV', 'development')
    app.config.from_object(config.get(env, config['default']))

    # Ensure required runtime folders exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'instance'), exist_ok=True)

    # Register all Blueprints
    from routes.auth_routes import auth_bp
    from routes.home_routes import home_bp
    from routes.food_routes import food_bp
    from routes.dashboard_routes import dashboard_bp
    from routes.history_routes import history_bp
    from routes.admin_routes import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(home_bp)
    app.register_blueprint(food_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(history_bp)
    app.register_blueprint(admin_bp)

    # Context processor to inject language and current translations across all templates
    @app.context_processor
    def inject_global_template_vars():
        from services.translation_service import get_translations
        lang = session.get('language', 'en')
        return {
            'lang': lang,
            't': get_translations(lang)
        }

    return app

app = create_app()

if __name__ == '__main__':
    # Initialize and seed database if not already populated
    from database.seed_data import seed_database
    seed_database()
    print("\n========================================================")
    print(" 🍽️  FoodLens AI Web Application is Running!")
    print(" Open in your browser: http://127.0.0.1:5000")
    print(" Admin credentials: admin@foodlens.ai / admin123")
    print("========================================================\n")
    app.run(debug=True, host='127.0.0.1', port=5000)

