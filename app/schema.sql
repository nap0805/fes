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

-- TOPS (01〜05: 公開, 06: 非公開)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Heavyweight Boxy Tee', 'TOPS', 8800, 1, 'tops_01.jpg'),
('Organic Cotton Relaxed Shirt', 'TOPS', 15400, 1, 'tops_02.jpg'),
('Merino Wool Crewneck Knit', 'TOPS', 19800, 1, 'tops_03.jpg'),
('Garment Dyed Sweatshirt', 'TOPS', 14300, 1, 'tops_04.jpg'),
('Minimalist Stand Collar Blouson', 'TOPS', 26400, 1, 'tops_05.jpg'),
('Prototype Cyber Shell Jacket [SECRET]', 'TOPS', 500000, 0, 'tops_06.jpg');

-- PANTS (01〜04: 公開, 05: 非公開)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Wide Tapered Chino Trousers', 'PANTS', 17600, 1, 'pants_01.jpg'),
('Pleated Wool Dress Slacks', 'PANTS', 22000, 1, 'pants_02.jpg'),
('Raw Selvedge Straight Denim', 'PANTS', 24200, 1, 'pants_03.jpg'),
('Ripstop Utility Cargo Pants', 'PANTS', 19800, 1, 'pants_04.jpg'),
('Zero-Day Tactical Trousers [SECRET]', 'PANTS', 450000, 0, 'pants_05.jpg');

-- BAGS (01〜04: 公開, 05: 非公開)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Minimal Leather Tote', 'BAGS', 14800, 1, 'bags_01.jpg'),
('Canvas Everyday Shoulder', 'BAGS', 9800, 1, 'bags_02.jpg'),
('Structured Crossbody Bag', 'BAGS', 16500, 1, 'bags_03.jpg'),
('Compact Utility Pouch', 'BAGS', 7400, 1, 'bags_04.jpg'),
('Archive Limited Trunk [SECRET]', 'BAGS', 999999, 0, 'bags_05.jpg');

-- SHOES (01〜04: 公開, 05: 非公開)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Smooth Calf Leather Derby', 'SHOES', 33000, 1, 'shoes_01.jpg'),
('Minimalist Court Sneakers', 'SHOES', 21000, 1, 'shoes_02.jpg'),
('Suede Penny Loafers', 'SHOES', 28600, 1, 'shoes_03.jpg'),
('Vibram Sole Trekking Boots', 'SHOES', 38500, 1, 'shoes_04.jpg'),
('Stealth Carbon Runner [SECRET]', 'SHOES', 600000, 0, 'shoes_05.jpg');

-- ACCESSORIES (01〜05: 公開, 06: 非公開)
INSERT INTO items (name, category, price, is_public, image_file) VALUES
('Brushed Silver Signet Ring', 'ACCESSORIES', 11000, 1, 'accessories_01.jpg'),
('Italian Leather Slim Belt', 'ACCESSORIES', 12100, 1, 'accessories_02.jpg'),
('Acetate Frame Sunglasses', 'ACCESSORIES', 18700, 1, 'accessories_03.jpg'),
('Ribbed Cashmere Beanie', 'ACCESSORIES', 9900, 1, 'accessories_04.jpg'),
('Chronograph Minimal Watch', 'ACCESSORIES', 42000, 1, 'accessories_05.jpg'),
('Admin Master Key Card [SECRET]', 'ACCESSORIES', 999999, 0, 'accessories_06.jpg');