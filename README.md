# 📚 ASTA — Library Management System

A full-featured web-based **Library Management System** built with **Flask**, **SQLAlchemy**, and **Bootstrap 5**. ASTA allows users to discover, borrow, and manage books while giving admins full control over the library catalog and user activity.

---

## 🌟 Features

### 👤 User Features

- **Register & Login** — Secure authentication with session management via Flask-Login
- **Browse Books** — View the full library catalog with cover images and details
- **Search Books** — Search books in real-time using the **Google Books API**
- **Borrow Books** — Borrow available books with automatic due date tracking (3-day period)
- **Return Books** — Submit return requests, pending admin approval
- **Overdue Alerts** — Automatic flash notifications for overdue borrowed books
- **User Profile** — Customizable profile with avatar selection and bio
- **Borrow History** — View personal borrow records with status and dates

### 🛠️ Admin Features

- **User Dashboard** — View and manage all registered users
- **Book Management** — Add, edit, and delete books from the catalog
- **Import from Google Books** — Search and import books directly from the Google Books API
- **Borrow Management** — View all active borrows across all users
- **Return Approval** — Approve book return requests and update inventory counts

---

## 🗂️ Project Structure

```
ASTA/
├── main.py               # Flask application entry point with all routes
├── db_models.py          # SQLAlchemy database models (User, Book, Borrow)
├── forms.py              # WTForms form definitions
├── create_admin.py       # Utility script to create an admin user
├── requirements.txt      # Python dependencies
├── instance/
│   └── project.db        # SQLite database (auto-generated)
├── static/               # Static assets (CSS, JS, images)
└── templates/            # Jinja2 HTML templates
    ├── base.html
    ├── index.html
    ├── login.html
    ├── register.html
    ├── books.html
    ├── book_preview.html
    ├── search.html
    ├── results.html
    ├── borrowed_books.html
    ├── dashboard.html
    ├── profile.html
    ├── edit_profile.html
    └── edit_book.html
```

---

## 🗄️ Database Models

| Model    | Table          | Description                                         |
| -------- | -------------- | --------------------------------------------------- |
| `User`   | `user_table`   | Stores registered users with roles and profile info |
| `Book`   | `book_table`   | Stores library book catalog with metadata           |
| `Borrow` | `borrow_table` | Tracks borrow records, due dates, and return status |

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10+**
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/asta-libmanagement.git
cd asta-libmanagement/ASTA
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Google Books API Key

Open `main.py` and replace the placeholder with your actual key:

```python
GOOGLE_API_KEY = "YOUR_GOOGLE_BOOKS_API_KEY_HERE"
```

> 🔑 Get your free API key from the [Google Cloud Console](https://console.cloud.google.com/).

### 5. Run the Application

```bash
python main.py
```

The app will start at **http://localhost:3000**

### 6. Create an Admin Account

Run the admin creation utility:

```bash
python create_admin.py
```

---

## 🔑 Default Routes

| Route                        | Description                 | Access    |
| ---------------------------- | --------------------------- | --------- |
| `/`                          | Landing / Home page         | Public    |
| `/register`                  | User registration           | Public    |
| `/login`                     | User login                  | Public    |
| `/logout`                    | Logout                      | Logged In |
| `/books`                     | Browse all library books    | Logged In |
| `/book/<id>`                 | Individual book preview     | Logged In |
| `/search`                    | Search via Google Books API | Logged In |
| `/borrow_book/<book_id>`     | Borrow a book               | Logged In |
| `/borrowed_books`            | View borrow records         | Logged In |
| `/return/<book_id>`          | Request a book return       | Logged In |
| `/profile`                   | User profile page           | Logged In |
| `/edit_profile`              | Edit profile avatar & bio   | Logged In |
| `/users`                     | Admin user dashboard        | Admin     |
| `/edit_book/<book_id>`       | Admin — edit a book         | Admin     |
| `/delete_book/<book_id>`     | Admin — delete a book       | Admin     |
| `/delete_user/<id>`          | Admin — delete a user       | Admin     |
| `/submit_return/<uid>/<bid>` | Admin — approve book return | Admin     |

---

## 🛠️ Tech Stack

| Layer        | Technology                         |
| ------------ | ---------------------------------- |
| Backend      | Python, Flask 3.1                  |
| ORM          | Flask-SQLAlchemy 3.1, SQLAlchemy 2 |
| Database     | SQLite (via SQLAlchemy)            |
| Auth         | Flask-Login 0.6                    |
| Forms        | Flask-WTF 1.2, WTForms 3.2         |
| Frontend     | Bootstrap 5 (via Bootstrap-Flask)  |
| External API | Google Books API                   |

---

## ⚙️ Environment & Configuration

| Setting                   | Default Value                           |
| ------------------------- | --------------------------------------- |
| `SECRET_KEY`              | Set in `main.py` (change in production) |
| `SQLALCHEMY_DATABASE_URI` | `sqlite:///project.db`                  |
| `GOOGLE_API_KEY`          | Set manually in `main.py`               |
| Server Port               | `3000`                                  |
| Debug Mode                | `True` (disable in production)          |

> ⚠️ **Production Notice**: Before deploying, set a strong `SECRET_KEY`, disable `debug=True`, and store sensitive keys using environment variables or a `.env` file.

---

## 📦 Dependencies

See [`requirements.txt`](./requirements.txt) for the full list. Key packages:

- `Flask` — Web framework
- `Flask-SQLAlchemy` — ORM integration
- `Flask-Login` — User session management
- `Flask-WTF` — Form handling with CSRF protection
- `Bootstrap-Flask` — Bootstrap 5 integration
- `requests` — HTTP client for Google Books API calls
- `email_validator` — Email field validation

---

## 📄 License

This project is developed as part of a **Capstone Project** and is intended for educational purposes.

---

## 👨‍💻 Author

**Sri Hari**  
Capstone Project — ASTA Library Management System  
© 2026
