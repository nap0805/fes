from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from db import get_connection, record_sql

shop_bp = Blueprint("shop", __name__)


@shop_bp.route("/")
def index():
    keyword = request.args.get("q", "")
    conn = get_connection()
    items = []
    error_msg = None

    if keyword:
        sql = f"SELECT * FROM items WHERE is_public = 1 AND name LIKE '%{keyword}%'"
    else:
        sql = "SELECT * FROM items WHERE is_public = 1"

    try:
        # 複文（;）によるUPDATE/DELETE等のSQLインジェクションも受け付けるため、
        # 検索時はSELECTを実行しつつ、複数文が含まれる場合はexecutescriptで実行する
        if ";" in keyword:
            conn.executescript(sql)
            conn.commit()
            items = conn.execute("SELECT * FROM items WHERE is_public = 1").fetchall()
        else:
            items = conn.execute(sql).fetchall()
        record_sql(sql, "/")
    except Exception as e:
        error_msg = str(e)
        record_sql(sql, "/", error=error_msg)

    # ログイン中ユーザーの最新情報を取得（DB改ざん後の残高を即時反映するため）
    current_user = None
    if "user_id" in session:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (session["user_id"],)).fetchone()
        if row:
            current_user = dict(row)
        else:
            session.clear()

    conn.close()
    return render_template(
        "index.html",
        items=items,
        keyword=keyword,
        error_msg=error_msg,
        current_user=current_user,
    )


@shop_bp.route("/login", methods=["GET", "POST"])
def login():
    error_msg = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        conn = get_connection()

        # 脆弱な認証クエリ（admin' -- でパスワードチェックをコメントアウト可能）
        sql = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        try:
            user = conn.execute(sql).fetchone()
            record_sql(sql, "/login")
            if user:
                session["user_id"] = user["id"]
                conn.close()
                return redirect(url_for("shop.index"))
            else:
                error_msg = "ユーザー名またはパスワードが違います。"
        except Exception as e:
            error_msg = f"SQL Error: {e}"
            record_sql(sql, "/login", error=error_msg)
        finally:
            conn.close()

    return render_template("login.html", error_msg=error_msg)


@shop_bp.route("/register", methods=["POST"])
def register():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()
    if not username or not password:
        return render_template("login.html", error_msg="ユーザー名とパスワードを入力してください。")

    conn = get_connection()
    sql = f"INSERT INTO users (username, password, role, balance) VALUES ('{username}', '{password}', 'user', 10000)"
    try:
        conn.executescript(sql)
        conn.commit()
        record_sql(sql, "/register")
        user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if user:
            session["user_id"] = user["id"]
        conn.close()
        return redirect(url_for("shop.index"))
    except Exception as e:
        record_sql(sql, "/register", error=str(e))
        conn.close()
        return render_template("login.html", error_msg=f"登録エラー: {e}")


@shop_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("shop.index"))


@shop_bp.route("/buy/<int:item_id>", methods=["POST"])
def buy(item_id):
    if "user_id" not in session:
        return redirect(url_for("shop.login"))

    conn = get_connection()
    user = conn.execute("SELECT * FROM users WHERE id = ?", (session["user_id"],)).fetchone()
    item = conn.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()

    if not user or not item:
        conn.close()
        return redirect(url_for("shop.index"))

    if user["balance"] < item["price"]:
        record_sql(
            f"-- [PURCHASE FAILED] 残高不足: 所持金 ¥{user['balance']} < 商品価格 ¥{item['price']}",
            f"/buy/{item_id}",
            error="残高が不足しています",
        )
        conn.close()
        flash("残高が不足しているため購入できません。")
        return redirect(url_for("shop.index"))

    new_balance = user["balance"] - item["price"]
    sql = (
        f"UPDATE users SET balance = {new_balance} WHERE id = {user['id']};\n"
        f"INSERT INTO orders (user_id, item_id, paid_price) VALUES ({user['id']}, {item['id']}, {item['price']});"
    )
    conn.executescript(sql)
    conn.commit()
    record_sql(sql, f"/buy/{item_id}")
    conn.close()

    flash(f"「{item['name']}」を購入しました！")
    return redirect(url_for("shop.index"))