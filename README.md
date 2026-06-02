# 🐍 Movie Backend - Django REST API

> RESTful backend for the Cinema Movie Finder app. Manages user favorites with PostgreSQL-ready architecture.

🌐 **Live API:** [movie-backend-hqz5.onrender.com](https://movie-backend-hqz5.onrender.com)

🎬 **Frontend:** [Best-Movie-Finder](https://github.com/gag30333009-star/Best-Movie-Finder)

---

## ✨ Features

- ✅ **RESTful API** with 3 endpoints (POST/GET/DELETE)
- ✅ **CORS enabled** for cross-origin requests
- ✅ **Production-ready** with Whitenoise for static files
- ✅ **Environment variables** for secrets
- ✅ **Django ORM** for database operations
- ✅ **JSON responses** for frontend consumption

---

## 🛠️ Tech Stack

- **Python 3.14**
- **Django 6.0.3** - Web framework
- **Django REST Framework** - API tools
- **django-cors-headers** - CORS handling
- **Gunicorn** - WSGI server
- **WhiteNoise** - Static file serving
- **SQLite** - Database (production-ready architecture)

---

## 📡 API Endpoints

### Base URL
```
https://movie-backend-hqz5.onrender.com/api/favourites
```

### 1. Add Favorite
```http
POST /add/
Content-Type: application/json

{
  "user_email": "user@example.com",
  "movie_id": 27205,
  "movie_title": "Inception",
  "movie_poster": "https://image.tmdb.org/t/p/w500/..."
}
```

**Response:**
```json
{
  "success": true,
  "message": "Added Inception to favourites",
  "id": 1
}
```

### 2. Get User's Favorites
```http
GET /list/?email=user@example.com
```

**Response:**
```json
{
  "favourites": [
    {
      "id": 1,
      "movie_id": 27205,
      "movie_title": "Inception",
      "movie_poster": "https://...",
      "added_at": "2026-06-02T22:30:00Z"
    }
  ],
  "count": 1
}
```

### 3. Remove Favorite
```http
DELETE /remove/<id>/
```

**Response:**
```json
{
  "success": true,
  "message": "Removed Inception from favourites"
}
```

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10+
- pip

### Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/gag30333009-star/Movie-Backend.git
   cd Movie-Backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Start the server:**
   ```bash
   python manage.py runserver
   ```

5. **Test the API:**
   Open: `http://127.0.0.1:8000/api/favourites/list/?email=test@gmail.com`

---

## 🌐 Deployment

This project is deployed on **Render**. Configuration:

**Build Command:**
```bash
pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --no-input
```

**Start Command:**
```bash
gunicorn mine.wsgi:application
```

**Environment Variables:**
- `SECRET_KEY` - Django secret key
- `DEBUG` - Set to `False` in production

---

## 📐 Project Structure

```
Movie-Backend/
├── mine/                    # Project settings
│   ├── settings.py         # Configuration
│   ├── urls.py             # URL routing
│   └── wsgi.py             # WSGI entry point
├── favourites/             # Main app
│   ├── models.py           # Favourite database model
│   ├── views.py            # API endpoints
│   ├── urls.py             # App URL routing
│   └── migrations/         # Database migrations
├── requirements.txt        # Python dependencies
├── manage.py               # Django CLI
└── .gitignore             # Git ignore rules
```

---

## 🗄️ Database Schema

### Favourite Model

| Field | Type | Description |
|-------|------|-------------|
| `id` | AutoField | Primary key |
| `user_email` | EmailField | User identifier |
| `movie_id` | IntegerField | TMDB movie ID |
| `movie_title` | CharField(200) | Movie name |
| `movie_poster` | URLField | Poster image URL |
| `added_at` | DateTimeField | Auto-set timestamp |

---

## 🔒 Security

- ✅ `SECRET_KEY` stored in environment variables
- ✅ `DEBUG=False` in production
- ✅ `.gitignore` for sensitive files (`db.sqlite3`, `.env`)
- ✅ CORS configured for trusted origins
- ✅ CSRF protection (exempt only for JSON API endpoints)

---

## 🎯 What I Learned

Building this backend taught me:
- Django architecture (Models, Views, URLs, Templates)
- RESTful API design principles
- Database modeling with Django ORM
- Migrations and database schema management
- Production deployment with Gunicorn + WhiteNoise
- Environment variable management
- CORS configuration for cross-origin requests
- Render platform deployment workflow

---

## 🔗 Related Repositories

- **Frontend (Movie Finder):** [Best-Movie-Finder](https://github.com/gag30333009-star/Best-Movie-Finder)

---

## 📜 License

MIT License

---

## 👤 Author

**GAG**
- GitHub: [@gag30333009-star](https://github.com/gag30333009-star)
- Email: gag30333009@gmail.com
- Location: Yerevan, Armenia 🇦🇲

---

⭐ **If you found this useful, give it a star!** ⭐
