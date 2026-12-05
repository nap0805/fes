import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "shop.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql")

# 監視画面に送信する直前のSQL実行ログ
last_sql_log = {
    "query": "待機中（ショップ側で操作を行うとここにSQLが表示されます）",
    "endpoint": "-",
    "error": None,
}


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def reset_db():
    """schema.sql を再実行してDBを初期状態へ復元する"""
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = get_connection()
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
    record_sql("-- [SYSTEM] データベースを初期状態にリセットしました", "/monitor/api/reset")


def init_db_if_needed():
    if not os.path.exists(DB_PATH):
        reset_db()


def record_sql(query: str, endpoint: str, error: str = None):
    last_sql_log["query"] = query
    last_sql_log["endpoint"] = endpoint
    last_sql_log["error"] = error