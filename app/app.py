import os
from flask import Flask
from db import init_db_if_needed
from routes.shop import shop_bp
from routes.monitor import monitor_bp

app = Flask(__name__)
app.secret_key = "dev-secret-key-for-school-fes"

app.register_blueprint(shop_bp)
app.register_blueprint(monitor_bp, url_prefix="/monitor")

if __name__ == "__main__":
    init_db_if_needed()
    port = int(os.environ.get("PORT", 5001))
    app.run(host="0.0.0.0", port=port, debug=True)