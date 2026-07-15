import sqlite3
import os

def init_db():
    if not os.path.exists('database'): os.makedirs('database')
    db_path = os.path.join('database', 'kma_shop.db')
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    
    # THÊM CỘT price VÀ image
    c.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT, role TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT, description TEXT, price REAL, image TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS comments (id INTEGER PRIMARY KEY, product_id INTEGER, author TEXT, content TEXT)''')
    
    c.execute("DELETE FROM users"); c.execute("DELETE FROM products"); c.execute("DELETE FROM comments")
    
    c.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
    c.execute("INSERT INTO users (username, password, role) VALUES ('carlos', 'carlos123', 'user')")
    
    # 8 SẢN PHẨM GIỐNG TRONG ẢNH
    products = [
        (1, 'Lightweight "l33t" Leather Jacket', 'Áo khoác da l33t cực ngầu cho hacker.', 1337.00, 'https://dummyimage.com/400x250/1b5c7e/fff&text=Leather+Jacket'),
        (2, 'Eggtastic, Fun, Food Eggcessories', 'Phụ kiện trứng vui nhộn.', 46.28, 'https://dummyimage.com/400x250/d2a679/fff&text=Eggtastic'),
        (3, 'Hexbug Battleground Tarantula', 'Nhện đồ chơi chiến đấu.', 0.25, 'https://dummyimage.com/400x250/cccccc/333&text=Hexbug'),
        (4, 'Eye Projectors', 'Máy chiếu hình con mắt đáng sợ.', 3.79, 'https://dummyimage.com/400x250/000/fff&text=Eye+Projectors'),
        (5, "There is No 'I' in Team", 'Biển hiệu team building.', 62.25, 'https://dummyimage.com/400x250/eeeeee/333&text=Team+Sign'),
        (6, "Couple's Umbrella", 'Ô đôi chống mưa tiện lợi.', 36.22, 'https://dummyimage.com/400x250/ff4d4d/fff&text=Umbrella'),
        (7, 'Waterproof Tea Bags', 'Túi lọc trà chống nước (rất vô dụng).', 29.08, 'https://dummyimage.com/400x250/999/fff&text=Tea+Bags'),
        (8, 'Sarcastic 9 Ball', 'Quả bóng số 9 mang tính mỉa mai.', 13.59, 'https://dummyimage.com/400x250/ffcc00/333&text=9+Ball')
    ]
    
    c.executemany("INSERT INTO products (id, name, description, price, image) VALUES (?, ?, ?, ?, ?)", products)
    c.execute("INSERT INTO comments (product_id, author, content) VALUES (1, 'wiener', 'Áo rất xịn, vải mát.')")
    
    conn.commit(); conn.close()
    print("Khởi tạo Database thành công với 8 sản phẩm mới!")

if __name__ == '__main__':
    init_db()