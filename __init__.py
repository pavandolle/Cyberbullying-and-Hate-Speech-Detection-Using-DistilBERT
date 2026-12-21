import os
from flask import Flask

def create_app():
    app = Flask(__name__)
    app.secret_key = os.urandom(24).hex()
    
    # Initialize DB
    from app.models.db import init_db
    init_db()

    # Import blueprints
    from app.routes.auth_routes import auth_bp
    from app.routes.main_routes import main_bp
    from app.routes.api_routes import api_bp
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix='/api')

    return app
