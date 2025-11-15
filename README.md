# HOTELEASE — Flask + MongoDB

A responsive hotel booking website with a simple recommendation system.

## Quick Start

1) Install dependencies
```bash
pip install -r requirements.txt
```

2) Start MongoDB locally (MongoDB Community Server) or set `MONGO_URI` env var.

3) Seed sample data
```bash
python seed_db.py
```

4) Run the app
```bash
python app.py
```

5) Open http://127.0.0.1:5000

### Default test user
- username: `yash`
- password: `123456`

## Recommendation Logic
- If logged in: suggests hotels that match your **preferred type** OR **preferred city**, sorted by rating/popularity.
- If not logged in: shows most popular hotels.

## Project Structure
```
HOTELEASE/
  app.py
  database.py
  seed_db.py
  requirements.txt
  templates/
    base.html
    index.html
    rooms.html
    login.html
    register.html
    bookings.html
  static/
    styles.css
    main.js
    assets/  (put your images/videos here)
```

> Put your images (room-1.jpg, room-2.jpg, room-3.jpg, news images, and luxury.mp4) into `static/assets/`.
