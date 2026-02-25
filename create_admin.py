from main import app, db, User

with app.app_context():
    db.create_all()
    
    admin_user = db.session.execute(db.select(User).where(User.username == "manoj")).scalar()
    if not admin_user:
        admin_user = User(
            full_name="Admin",
            username="manoj",
            email="admin@example.com",
            password="admin123",
            role="admin"
        )
        db.session.add(admin_user)
        db.session.commit()
        print("Admin user created: manoj")
