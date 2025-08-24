from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
import os

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_name=None):
    app = Flask(__name__)
    
    # Configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
        'DATABASE_URL', 
        'postgresql://survey_user:survey_password@localhost:5432/survey_db'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app, 
         resources={r"/api/*": {"origins": "*"}}, 
         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
         allow_headers=["Content-Type", "Authorization", "Accept"],
         supports_credentials=True,
         preflight_continue=False)
    
    # Register blueprints
    from app.blueprints.survey_routes import survey_bp
    from app.blueprints.response_routes import response_bp
    
    app.register_blueprint(survey_bp, url_prefix='/api/surveys')
    app.register_blueprint(response_bp, url_prefix='/api/responses')
    
    # CORS preflight handler - more specific to avoid redirects
    @app.route('/api/surveys', methods=['OPTIONS'])
    @app.route('/api/surveys/', methods=['OPTIONS'])
    @app.route('/api/responses', methods=['OPTIONS'])
    @app.route('/api/responses/', methods=['OPTIONS'])
    def handle_cors_preflight():
        response = app.make_default_options_response()
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization, Accept'
        response.headers['Access-Control-Max-Age'] = '86400'  # Cache preflight for 24 hours
        return response
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Resource not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        import traceback
        print(f"500 Error: {str(error)}")
        print(f"Traceback: {traceback.format_exc()}")
        return {'error': str(error)}, 500
    
    return app
