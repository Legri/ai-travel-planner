from flask import Flask
from flask_cors import CORS

from routes.planner import planner

app = Flask(__name__)

CORS(app)

app.register_blueprint(planner)

@app.route("/")
def home():
    return {
        "status": "success",
        "message": "AI Travel Planner API працює"
    }

if __name__ == "__main__":
    app.run(debug=True)