import os
import logging
from flask import Flask
from config import Config
from extensions import db 
from controllers.auth_controller import auth_bp
    
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize db with app
    db.init_app(app)

    # Configure logging
    os.makedirs(app.config['LOG_FOLDER'], exist_ok=True)
    logging.basicConfig(
        filename=f"{app.config['LOG_FOLDER']}/app.log",
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s'
    )

    # Register blueprints
    from controllers.file_controller import file_bp
    app.register_blueprint(file_bp)
    app.register_blueprint(auth_bp)

    # Create tables
    with app.app_context():
        db.create_all()

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
