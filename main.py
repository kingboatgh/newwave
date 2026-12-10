import os
from dotenv import load_dotenv

# Load environment variables from .env file (explicit path so it works regardless of cwd)
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

from flask import Flask

def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev')
    app.config['STREAMING_ENABLED'] = os.environ.get('STREAMING_ENABLED', 'true').lower() == 'true'

    # Register routes
    from routes import register_routes
    register_routes(app)

    return app

app = create_app()

def main():
    app.run(port=int(os.environ.get('PORT', 8080)), debug=True)

if __name__ == "__main__":
    main()