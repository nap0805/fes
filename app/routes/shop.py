from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from db import get_connection, record_sql

shop_bp = Blueprint("shop", __name__)

CATEGORIES = ["TOPS", "PANTS", "BAGS", "SHOES", "ACCESSORIES"]


@shop_bp.route("/")
def index():
    keyword = request.args.get("q", "")
    category = request.args.get("category", "")
    view_mode = request.args.get("view", "")
    open_cart = request.args.get("cart", "") == "1"

    conn = get_connection()
    items = []
    error_msg = None

    if view_mode != "categories":
        if keyword:
            sql = f"SELECT * FROM items WHERE is_public = 1 AND name LIKE '%{keyword}%'"
        elif category:
            sql = f"SELECT * FROM items WHERE is_public = 1 AND category = '{category}'"
        else:
            sql = "SELECT * FROM items WHERE is_public = 1"

        try:
            if ";" in keyword or ";" in category:
                conn.executescript(sql)
                conn.commit()
                items = conn.execute("SELECT * FROM items WHERE is_public = 1").fetchall()
            else:
                items = conn.execute(sql).fetchall()
            record_sql(sql, "/")
        except Exception as e:
            error_msg = str(e)
            record_sql(sql, "/", error=error_msg)

    current_user = None
    if "user_id" in session:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (session["user_id"],)).fetchone()
        if row:
            current_user = dict(row)
        else:
            session.clear()

    cart_ids = session.get("cart", [])
    cart_items = []
    cart_total = 0
    for idx, item_id in enumerate(cart_ids):
        row = conn.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()
        if row:
            item_dict = dict(row)
            item_dict["cart_index"] = idx
            cart_items.append(item_dict)
            cart_total += item_dict["price"]

    conn.close()
    return render_template(
        "index.html",
        items=items,
        categories=CATEGORIES,
        keyword=keyword,
        category=category,
        view_mode=view_mode,
        error_msg=error_msg,
        current_user=current_user,
        cart_items=cart_items,
        cart_total=cart_total,
        open_cart=open_cart,
    )


@shop_bp.route("/login", methods=["GET", "POST"])
def login():
    error_msg = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        conn = get_connection()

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


@shop_bp.route("/cart/add/<int:item_id>", methods=["POST"])
def add_to_cart(item_id):
    cart = session.get("cart", [])
    cart.append(item_id)
    session["cart"] = cart
    flash("カートに商品を追加しました。")
    return redirect(url_for("shop.index"))


@shop_bp.route("/cart/remove/<int:cart_index>", methods=["POST"])
def remove_from_cart(cart_index):
    cart = session.get("cart", [])
    if 0 <= cart_index < len(cart):
        cart.pop(cart_index)
        session["cart"] = cart
    return redirect(url_for("shop.index", cart="1"))


@shop_bp.route("/checkout", methods=["POST"])
def checkout():
    if "user_id" not in session:
        flash("購入するにはログインしてください。")
        return redirect(url_for("shop.login"))

    cart_ids = session.get("cart", [])
    if not cart_ids:
        flash("カートが空です。")
        return redirect(url_for("shop.index"))

    conn = get_connection()
    user = conn.execute("SELECT * FROM users WHERE id = ?", (session["user_id"],)).fetchone()
    if not user:
        conn.close()
        return redirect(url_for("shop.login"))

    target_items = []
    total_price = 0
    for item_id in cart_ids:
        item = conn.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()
        if item:
            target_items.append(item)
            total_price += item["price"]

    if user["balance"] < total_price:
        record_sql(
            f"-- [CHECKOUT FAILED] 残高不足: 所持金 ¥{user['balance']} < カート合計 ¥{total_price}",
            "/checkout",
            error="残高が不足しています",
        )
        conn.close()
        flash(f"残高が不足しています（合計 ¥{total_price:,} / 所持金 ¥{user['balance']:,}）。")
        return redirect(url_for("shop.index", cart="1"))

    new_balance = user["balance"] - total_price
    statements = [f"UPDATE users SET balance = {new_balance} WHERE id = {user['id']};"]
    for item in target_items:
        statements.append(
            f"INSERT INTO orders (user_id, item_id, paid_price) VALUES ({user['id']}, {item['id']}, {item['price']});"
        )

    sql = "\n".join(statements)
    conn.executescript(sql)
    conn.commit()
    record_sql(sql, "/checkout")
    conn.close()

    session["cart"] = []
    flash(f"{len(target_items)}点の商品（合計 ¥{total_price:,}）を購入しました！")
    return redirect(url_for("shop.index"))