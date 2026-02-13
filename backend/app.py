from flask import Flask, send_from_directory
from flask_cors import CORS

from routes.auth import auth_bp
from routes.crops import crops_bp
from routes.orders import orders_bp
from routes.admin import admin_bp

app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)

app.register_blueprint(auth_bp)
app.register_blueprint(crops_bp)
app.register_blueprint(orders_bp)
app.register_blueprint(admin_bp)

@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")

if __name__ == "__main__":
    app.run(debug=True)
