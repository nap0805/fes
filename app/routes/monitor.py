from flask import Blueprint, jsonify, render_template
from db import get_connection, last_sql_log, reset_db

monitor_bp = Blueprint("monitor", __name__)


@monitor_bp.route("/")
def monitor_page():
    return render_template("monitor.html")


@monitor_bp.route("/api/state")
def api_state():
    conn = get_connection()
    try:
        users = [dict(row) for row in conn.execute("SELECT * FROM users").fetchall()]
        items = [dict(row) for row in conn.execute("SELECT * FROM items").fetchall()]
        orders = [dict(row) for row in conn.execute("SELECT * FROM orders").fetchall()]
    except Exception as e:
        # テーブル削除（DROP TABLE）攻撃を受けた場合でも画面が落ちないようにする
        return jsonify({
            "sql_log": last_sql_log,
            "db_error": str(e),
            "users": [],
            "items": [],
            "orders": [],
        })
    finally:
        conn.close()

    return jsonify({
        "sql_log": last_sql_log,
        "db_error": None,
        "users": users,
        "items": items,
        "orders": orders,
    })


@monitor_bp.route("/api/reset", methods=["POST"])
def api_reset():
    reset_db()
    return jsonify({"status": "ok"})