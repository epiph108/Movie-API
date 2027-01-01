# Movie API

![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)

🔗 **Live demo:** coming soon

A REST API built with FastAPI for managing movies, with JWT authentication and user/admin roles. Admins can add, replace, update and delete movies, and logged-in users can view them.

## Table of Contents

- [1. Introduction](#1-introduction)
- [2. Getting Started](#2-getting-started)
- [3. Usage](#3-usage)
- [4. Project Structure](#4-project-structure)
- [5. Database Models](#5-database-models)
- [6. API Routes](#6-api-routes)

---

## 1. Introduction

### 1.1 Features

- User registration and login with JWT
- Passwords stored as Argon2 hashes
- User and admin roles
- Movie CRUD, including both PUT and PATCH
- Input validation with Pydantic
- Settings and secrets loaded from `.env`

### 1.2 Tech Stack

- Python, FastAPI
- SQLAlchemy and SQLite
- Pydantic v2
- PyJWT and pwdlib (Argon2)

## 2. Getting Started

### 2.1 Prerequisites

- Python 3.12 or newer
- Git

### 2.2 Installation

```bash
git clone <your-repo-url>
cd <your-repo-folder>

python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 2.3 Environment Variables

Create a `.env` file in the project root:

```
APP_NAME=Movie API
DATABASE_URL=sqlite:///./movies.db
SECRET_KEY=replace_with_your_own_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Generate a secret key with:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 2.4 Run the Server

```bash
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs in your browser. Database tables are created automatically on startup.

## 3. Usage

1. Register with `POST /api/auth/register` (password of at least 8 characters).
2. In `/docs`, click **Authorize**. Enter your email as the username, then your password.
3. View movies with `GET /api/movies`.

### 3.1 Make the First Admin

Nobody can register as admin. Register the account first, then run this script from the project folder:

```bash
python create_admin.py
```

Enter the email of the account to promote.

## 4. Project Structure

```
Github-Movie-API/
├── .env                  # secrets (not uploaded to Git)
├── .gitignore
├── requirements.txt
├── create_admin.py       # makes a user an admin
├── README.md
└── app/
    ├── main.py           # starts the app
    ├── dependencies.py   # current user and admin check
    ├── core/
    │   ├── config.py     # settings
    │   └── security.py   # hashing and JWT
    ├── db/
    │   └── database.py   # database connection
    ├── models/
    │   ├── user.py
    │   └── movie.py
    ├── schemas/
    │   ├── user.py       # user schemas
    │   └── movie.py      # movie schemas
    └── routers/
        ├── auth.py       # register, login, me
        └── movies.py     # movie CRUD
```

## 5. Database Models

| Model | Main fields                                                   |
| ----- | ------------------------------------------------------------- |
| User  | id, email, password_hash, role                                |
| Movie | id, title, director, genre, release_year, description, poster |

## 6. API Routes

| Method | URL                  | Who            | Purpose            |
| ------ | -------------------- | -------------- | ------------------ |
| GET    | `/`                  | Anyone         | Check API is up    |
| POST   | `/api/auth/register` | Anyone         | Create an account  |
| POST   | `/api/auth/login`    | Anyone         | Get a token        |
| GET    | `/api/auth/me`       | Logged-in user | View own account   |
| POST   | `/api/movies`        | Admin          | Add a movie        |
| GET    | `/api/movies`        | Logged-in user | List movies        |
| GET    | `/api/movies/{id}`   | Logged-in user | View one movie     |
| PUT    | `/api/movies/{id}`   | Admin          | Replace a movie    |
| PATCH  | `/api/movies/{id}`   | Admin          | Update some fields |
| DELETE | `/api/movies/{id}`   | Admin          | Delete a movie     |

Errors: **401** without a valid token, **403** for a normal user on an admin route, **404** for a missing movie, **422** for invalid input.
