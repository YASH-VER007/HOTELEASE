from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from werkzeug.security import generate_password_hash, check_password_hash
from bson import ObjectId
from database import hotels, users, bookings
import os

app = Flask(__name__, template_folder="templates", static_folder="static")
app.secret_key = os.getenv("SECRET_KEY", "dev_secret_key_change_me")

# --------- Helpers ---------
def current_user():
    if "user_id" in session:
        return users.find_one({"_id": ObjectId(session["user_id"])})
    return None

# --------- Routes (Pages) ---------
@app.route("/")
def home():
    featured = list(hotels.find().sort("popularity", -1).limit(3))
    return render_template("index.html", featured=featured, user=current_user())

@app.route("/rooms")
def rooms_page():
    city = request.args.get("city")
    q = {}
    if city:
        q["city"] = city
    rooms = list(hotels.find(q).sort("price", 1))
    cities = sorted(hotels.distinct("city"))
    return render_template("rooms.html", rooms=rooms, cities=cities, selected_city=city, user=current_user())

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = users.find_one({"username": username})
        if user and check_password_hash(user["password"], password):
            session["user_id"] = str(user["_id"])
            flash("Logged in successfully!", "success")
            return redirect(url_for("home"))
        flash("Invalid credentials", "error")
    return render_template("login.html", user=current_user())

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        preferred_type = request.form.get("preferred_type") or "Luxury"
        preferred_city = request.form.get("preferred_city") or "Delhi"
        if users.find_one({"username": username}):
            flash("Username already exists.", "error")
            return redirect(url_for("register"))
        users.insert_one({
            "username": username,
            "password": generate_password_hash(password),
            "preferred_type": preferred_type,
            "preferred_city": preferred_city
        })
        flash("Registration successful. Please login.", "success")
        return redirect(url_for("login"))
    cities = sorted(hotels.distinct("city"))
    types = sorted(hotels.distinct("type"))
    return render_template("register.html", cities=cities, types=types, user=current_user())

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out.", "info")
    return redirect(url_for("home"))

@app.route("/book/<hotel_id>", methods=["POST"])
def book(hotel_id):
    user = current_user()
    if not user:
        flash("Please login to book.", "error")
        return redirect(url_for("login"))
    checkin = request.form.get("checkin")
    checkout = request.form.get("checkout")
    guests = request.form.get("guests", "1")
    hotel = hotels.find_one({"_id": ObjectId(hotel_id)})
    if not hotel:
        flash("Hotel not found.", "error")
        return redirect(url_for("rooms_page"))
    bookings.insert_one({
        "user_id": user["_id"],
        "hotel_id": hotel["_id"],
        "checkin": checkin,
        "checkout": checkout,
        "guests": guests
    })
    flash(f"Booking confirmed at {hotel['name']}!", "success")
    return redirect(url_for("my_bookings"))

@app.route("/my-bookings")
def my_bookings():
    user = current_user()
    if not user:
        return redirect(url_for("login"))
    my = list(bookings.aggregate([
        {"$match": {"user_id": user["_id"]}},
        {"$lookup": {
            "from": "hotels",
            "localField": "hotel_id",
            "foreignField": "_id",
            "as": "hotel"
        }},
        {"$unwind": "$hotel"}
    ]))
    return render_template("bookings.html", bookings=my, user=user)

# --------- API (JSON) ---------
@app.route("/api/recommend")
def api_recommend():
    user = current_user()
    query = {}
    if user:
        query = {
            "$or": [
                {"type": user.get("preferred_type", "")},
                {"city": user.get("preferred_city", "")}
            ]
        }
        results = list(hotels.find(query).sort([("rating", -1), ("popularity", -1)]).limit(6))
    else:
        results = list(hotels.find().sort([("popularity", -1), ("rating", -1)]).limit(6))
    for r in results:
        r["_id"] = str(r["_id"])
    return jsonify(results)

@app.route("/api/rooms")
def api_rooms():
    return jsonify(list(hotels.find({}, {"_id": 0})))

# Utility: simple health check
@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(debug=True)
