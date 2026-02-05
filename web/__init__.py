import flask

def create_app():
    app = flask.Flask(__name__)
    from .views import index
    app.register_blueprint(index.init)

    return app