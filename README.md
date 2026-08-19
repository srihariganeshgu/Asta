# ASTA — Library Management System

ASTA is a full-featured web-based Library Management System built using Flask, SQLAlchemy, and Bootstrap. It enables users to browse, borrow, and manage books while providing administrators with complete control over the library catalog and user activity.

---

## Overview

ASTA provides a structured platform for managing library operations with both user-facing and administrative capabilities:

- User authentication and session management  
- Book browsing with detailed metadata  
- Real-time search integration using Google Books API  
- Borrow and return workflow with due date tracking  
- Administrative control over users and catalog  
- Borrow tracking and return approval system  

---

## Technology Stack

| Category | Technology |
|----------|------------|
| Backend | Python, Flask |
| ORM | Flask-SQLAlchemy, SQLAlchemy |
| Database | SQLite |
| Authentication | Flask-Login |
| Forms | Flask-WTF, WTForms |
| Frontend | HTML5, CSS3, Bootstrap 5 |
| External API | Google Books API |

---

## Project Structure

    ASTA/
    ├── main.py               # Flask application entry point
    ├── db_models.py          # Database models (User, Book, Borrow)
    ├── forms.py              # Form definitions
    ├── create_admin.py       # Admin creation script
    ├── requirements.txt      # Dependencies
    ├── instance/
    │   └── project.db        # SQLite database
    ├── static/               # CSS, JS, images
    └── templates/            # HTML templates

---

## Database Models

| Model  | Table         | Description |
|--------|--------------|------------|
| User   | user_table   | Stores user accounts and roles |
| Book   | book_table   | Stores book catalog metadata |
| Borrow | borrow_table | Tracks borrow records and return status |

---

## Installation

### Prerequisites

- Python 3.10 or later  
- pip  

### Clone the Repository

    git clone https://github.com/your-username/asta-libmanagement.git
    cd asta-libmanagement/ASTA

### Create Virtual Environment

    python -m venv venv
    venv\Scripts\activate        # Windows
    source venv/bin/activate     # macOS / Linux

### Install Dependencies

    pip install -r requirements.txt

---

## Configuration

### Google Books API

Set your API key in `main.py`:

    GOOGLE_API_KEY = "YOUR_GOOGLE_BOOKS_API_KEY"

---

## Running the Application

    python main.py

The application will be available at:

    http://localhost:3000

---

## Admin Setup

Create an admin account:

    python create_admin.py

---

## Core Features

User Features:
- User registration and login  
- Browse and search books  
- Borrow and return books  
- View borrow history  
- Profile management  

Admin Features:
- Manage users  
- Add, edit, and delete books  
- Import books from Google Books API  
- View active borrows  
- Approve return requests  

---

## Routes

| Route | Description | Access |
|------|------------|--------|
| / | Home page | Public |
| /register | User registration | Public |
| /login | User login | Public |
| /logout | Logout | Logged In |
| /books | Browse books | Logged In |
| /book/<id> | Book details | Logged In |
| /search | Search books | Logged In |
| /borrow_book/<id> | Borrow book | Logged In |
| /borrowed_books | Borrow records | Logged In |
| /return/<id> | Request return | Logged In |
| /profile | User profile | Logged In |
| /edit_profile | Edit profile | Logged In |
| /users | User management | Admin |
| /edit_book/<id> | Edit book | Admin |
| /delete_book/<id> | Delete book | Admin |
| /delete_user/<id> | Delete user | Admin |
| /submit_return/<uid>/<bid> | Approve return | Admin |

---

## Environment Configuration

| Setting | Default |
|--------|--------|
| SECRET_KEY | Defined in main.py |
| SQLALCHEMY_DATABASE_URI | sqlite:///project.db |
| GOOGLE_API_KEY | Set manually |
| Server Port | 3000 |
| Debug Mode | True |

For production:
- Use environment variables  
- Disable debug mode  
- Set a secure secret key  

---

## Dependencies

Key packages:

- Flask  
- Flask-SQLAlchemy  
- Flask-Login  
- Flask-WTF  
- Bootstrap-Flask  
- requests  
- email_validator  

Refer to requirements.txt for full details.

---

## Deployment

Steps:
1. Configure environment variables  
2. Set up database  
3. Deploy using a Python hosting service (Render, Railway, or VPS)  

---

## License

This project is developed as part of a capstone project and is intended for educational purposes.

---

## Author

Sri Hari  
ASTA Library Management System  
2026
