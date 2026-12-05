from flask import Blueprint, render_template, request
from db import get_connection, record_sql

shop_bp = Blueprint("shop", __name__)


@shop_bp.route("/")
def index():
    keyword = request.args.get("q", "")
    conn = get_connection()
    items = []
    error_msg = None

    # フェーズ1時点でも検索枠からSQLの動きを確認できるよう、生SQLを組み立てる
    if keyword:
        sql = f"SELECT * FROM items WHERE is_public = 1 AND name LIKE '%{keyword}%'"
    else:
        sql = "SELECT * FROM items WHERE is_public = 1"

    try:
        cursor = conn.execute(sql)
        items = cursor.fetchall()
        record_sql(sql, "/")
    except Exception as e:
        error_msg = str(e)
        record_sql(sql, "/", error=error_msg)
    finally:
        conn.close()

    return render_template("index.html", items=items, keyword=keyword, error_msg=error_msg)


@shop_bp.route("/login")
def login():
    return render_template("login.html")