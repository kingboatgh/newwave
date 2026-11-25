from src.blueprints.movies import movies_blueprint
from src.blueprints.streaming import streaming_blueprint

def register_routes(app):
    app.register_blueprint(movies_blueprint)
    app.register_blueprint(streaming_blueprint)