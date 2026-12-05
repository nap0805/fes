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
    image_file TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    item_id INTEGER NOT NULL,
    paid_price INTEGER NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

-- 初期ユーザーデータ
INSERT INTO users (username, password, role, balance) VALUES
('admin', 'SuperSecretAdminPass2026!', 'admin', 9999999),
('guest', 'guest123', 'user', 10000),
('alice', 'alice_pw', 'user', 25000);

-- 初期商品データ（bag_01〜04は公開、bag_05は検索SQLiで出現する非公開アイテム）
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Minimal Leather Tote', 'BAG', 14800, 1, 'bag_01.jpg'),
('Canvas Everyday Shoulder', 'BAG', 9800, 1, 'bag_02.jpg'),
('Structured Crossbody Bag', 'BAG', 16500, 1, 'bag_03.jpg'),
('Compact Utility Pouch', 'BAG', 7400, 1, 'bag_04.jpg'),
('Archive Limited Trunk [SECRET]', 'BAG', 999999, 0, 'bag_05.jpg');