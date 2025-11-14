from flask import Flask
from flask_cors import CORS
from blueprints.basic import basic_endpoints

def create_app():
    app = Flask(__name__)
    CORS(app)
    
    app.register_blueprint(basic_endpoints, url_prefix="/something")
    
    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)