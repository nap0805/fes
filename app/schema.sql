DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS items;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'user',
    balance INTEGER NOT NULL DEFAULT 10000
);

CREATE TABLE items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price INTEGER NOT NULL,
    is_public INTEGER NOT NULL DEFAULT 1,
    image_color TEXT NOT NULL DEFAULT '#1f2937'
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    item_id INTEGER NOT NULL,
    paid_price INTEGER NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

-- 初期ユーザーデータ（平文パスワードでSQLiの可視化を分かりやすくする）
INSERT INTO users (username, password, role, balance) VALUES
('admin', 'SuperSecretAdminPass2026!', 'admin', 9999999),
('guest', 'guest123', 'user', 10000),
('alice', 'alice_pw', 'user', 25000);

-- 初期商品データ（is_public = 0 は通常検索で隠される非公開・秘密商品）
INSERT INTO items (name, category, price, is_public, image_color) VALUES
('Black Shirts', 'SHIRTS', 13200, 1, '#1e242b'),
('Green Knit Pants', 'PANTS', 18700, 1, '#15803d'),
('Bamboo Clutch Bag', 'BAG', 12100, 1, '#b45309'),
('Organic Cotton Shirts', 'SHIRTS', 15400, 1, '#e5e7eb'),
('Secret Prototype Jacket', 'SECRET', 0, 0, '#991b1b'),
('Admin Master Key Card', 'SECRET', 999999, 0, '#4c1d95');