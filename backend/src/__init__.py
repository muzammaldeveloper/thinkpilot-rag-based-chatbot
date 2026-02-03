from flask import Flask

def create_app():
    app = Flask(__name__)

    @app.route('/')
    def home():
        return "Multisource Text Extraction & Semantic Search System is running!"

    return app
