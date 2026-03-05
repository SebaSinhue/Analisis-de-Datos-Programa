print("main.py ejecutado")

from flask import Flask
from app.routes.dashboard import dashboard_bp
from app.routes.upload import upload_bp
from app.routes.export import export_bp

def create_app():
    app = Flask(__name__, template_folder="templates", static_folder="static")

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(upload_bp)
    app.register_blueprint(export_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=False)