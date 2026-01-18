from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# ---------- DATABASE ----------
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    db = get_db()
    db.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        email TEXT,
        password TEXT
    )
    """)
    db.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        room TEXT,
        phone TEXT,
        checkin TEXT
    )
    """)
    db.commit()

init_db()

# ---------- HOME ----------
@app.route("/")
def home():
    return "🏨 Hotel Booking Backend Running!"

# ---------- ROOMS ----------
@app.route("/rooms")
def rooms():
    return jsonify([
        {
            "id": 1,
            "name": "Deluxe Room",
            "description": "A comfortable room with all basic amenities.",
            "price": 3000,
            "available": True,
            "image": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c"
        },
        {
            "id": 2,
            "name": "Luxury Room",
            "description": "Spacious room with luxurious facilities.",
            "price": 5000,
            "available": False,
            "image": "https://images.unsplash.com/photo-1590490356695-2b2a4f78f2be"
        },
        {
            "id": 3,
            "name": "Suite Room",
            "description": "Premium suite with VIP services.",
            "price": 8000,
            "available": True,
            "image": "https://images.unsplash.com/photo-1611892440504-42a792e24d32"
        }
    ])

# ---------- SIGNUP ----------
@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    db = get_db()
    db.execute(
        "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
        (data["username"], data["email"], data["password"])
    )
    db.commit()
    return jsonify({"message": "Signup successful"})

# ---------- LOGIN ----------
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    db = get_db()
    user = db.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (data["email"], data["password"])
    ).fetchone()

    if user:
        return jsonify({"success": True})
    return jsonify({"success": False})

# ---------- BOOK ROOM ----------
@app.route("/book", methods=["POST"])
def book():
    data = request.json
    db = get_db()
    db.execute(
        "INSERT INTO bookings (username, room, phone, checkin) VALUES (?, ?, ?, ?)",
        (data["username"], data["room"], data["phone"], data["checkin"])
    )
    db.commit()
    return jsonify({"message": "Booking confirmed"})

# ---------- ADMIN ----------
@app.route("/admin/bookings")
def admin():
    db = get_db()
    bookings = db.execute("SELECT * FROM bookings").fetchall()
    return jsonify([dict(row) for row in bookings])

# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)
