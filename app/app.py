from flask import Flask
from db import init_db_if_needed
from routes.shop import shop_bp
from routes.monitor import monitor_bp

app = Flask(__name__)
app.secret_key = "dev-secret-key-for-school-fes"

# ブループリント登録（将来 /monitor を /admin に変える場合はここを変更）
app.register_blueprint(shop_bp)
app.register_blueprint(monitor_bp, url_prefix="/monitor")

if __name__ == "__main__":
    init_db_if_needed()
    app.run(host="0.0.0.0", port=5000, debug=True)