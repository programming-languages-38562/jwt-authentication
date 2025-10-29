import os
import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config
from extensions import db
# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Configure logging
os.makedirs(app.config['LOG_FOLDER'], exist_ok=True)
logging.basicConfig(
    filename=os.path.join(app.config['LOG_FOLDER'], 'app.log'),
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

# Register blueprints AFTER db is initialized
with app.app_context():
    from controllers.file_controller import file_bp
    app.register_blueprint(file_bp)
    from controllers.auto_controller import auth
    app.register_blueprint(auth)
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)
