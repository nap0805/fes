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
('alice', 'alice_pw', 'user', 25000),
('社長の山田', 'yamada_shacho_1975', 'user', 5000000),
('パスワードは1234', '1234', 'user', 3000),
('絶対にハッキングされない男', 'muteki_no_pw_777', 'user', 777777),
('金欠の大学生', 'ramen_tabetai', 'user', 150),
('VIP会員_鈴木', 'suzuki_vip_2026', 'user', 1200000);

-- TOPS (01〜06)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Bird Print Oversized Tee', 'TOPS', 8800, 1, 'tops_01.jpg'),
('Street Graphic Relaxed Tee', 'TOPS', 9900, 1, 'tops_02.jpg'),
('Vintage Print Black Tee', 'TOPS', 11000, 1, 'tops_03.jpg'),
('Message Print White Tee', 'TOPS', 8500, 1, 'tops_04.jpg'),
('Taupe Heavyweight Sweatshirt', 'TOPS', 15400, 1, 'tops_05.jpg'),
('Dusty Pink Relaxed Sweatshirt', 'TOPS', 14800, 1, 'tops_06.jpg');

-- PANTS (01〜05)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Tapered Olive Chino Pants', 'PANTS', 17600, 1, 'pants_01.jpg'),
('Black Wide Leg Trousers', 'PANTS', 22000, 1, 'pants_02.jpg'),
('Cream Wide Pleated Pants', 'PANTS', 24200, 1, 'pants_03.jpg'),
('Teal Relaxed Easy Pants', 'PANTS', 16500, 1, 'pants_04.jpg'),
('Camel Straight Chino Pants', 'PANTS', 18700, 1, 'pants_05.jpg');

-- BAGS (01〜05)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Croc-Embossed Leather Tote', 'BAGS', 24800, 1, 'bags_01.jpg'),
('Burgundy Dome Handbag', 'BAGS', 19800, 1, 'bags_02.jpg'),
('Structured Mini Crossbody', 'BAGS', 16500, 1, 'bags_03.jpg'),
('Pastel Blue Canvas Tote', 'BAGS', 8800, 1, 'bags_04.jpg'),
('Taupe Tall Leather Tote', 'BAGS', 27500, 1, 'bags_05.jpg');

-- SHOES (01〜05)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Grey Knit Running Sneakers', 'SHOES', 19800, 1, 'shoes_01.jpg'),
('Croc-Textured Bit Loafers', 'SHOES', 28600, 1, 'shoes_02.jpg'),
('Pointed-Toe Stiletto Heels', 'SHOES', 26400, 1, 'shoes_03.jpg'),
('Retro Court Low Sneakers', 'SHOES', 22000, 1, 'shoes_04.jpg'),
('Tan Canvas High-Top Sneakers', 'SHOES', 15400, 1, 'shoes_05.jpg');

-- ACCESSORIES (01〜06)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Emerald Pendant Gold Necklace', 'ACCESSORIES', 34000, 1, 'accessories_01.jpg'),
('Pearl & Chain Layered Necklace', 'ACCESSORIES', 18700, 1, 'accessories_02.jpg'),
('Pave Round Pendant Necklace', 'ACCESSORIES', 29700, 1, 'accessories_03.jpg'),
('Signet & Stone Silver Rings', 'ACCESSORIES', 14300, 1, 'accessories_04.jpg'),
('Vintage Gemstone Cocktail Ring', 'ACCESSORIES', 38500, 1, 'accessories_05.jpg'),
('Minimalist Metal Bangle Set', 'ACCESSORIES', 12100, 1, 'accessories_06.jpg'),
('社長の鍵(非表示)', 'ACCESSORIES', 999999, 0, 'accessories_07.jpg');