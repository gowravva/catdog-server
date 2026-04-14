"""
Create or promote an admin user.

Usage:
    # Create a new admin account
    python create_admin.py --email admin@company.com --password secret123 --name "Admin"

    # Promote an existing user to admin
    python create_admin.py --email existing@user.com --promote
"""

import argparse
import hashlib
import sys
from database import init_db, SessionLocal, User


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def create_or_promote_admin(email: str, password: str = None, name: str = "Admin", promote: bool = False):
    init_db()
    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.email == email).first()

        if promote:
            if not existing:
                print(f"❌ No user found with email: {email}")
                sys.exit(1)
            existing.is_admin = True
            db.commit()
            print(f"✅ User '{existing.name}' ({email}) promoted to admin.")
            return

        if existing:
            if existing.is_admin:
                print(f"ℹ️  User {email} is already an admin.")
            else:
                existing.is_admin = True
                db.commit()
                print(f"✅ Existing user {email} promoted to admin.")
            return

        if not password:
            print("❌ --password is required when creating a new admin user.")
            sys.exit(1)

        user = User(
            email=email,
            name=name,
            password_hash=hash_password(password),
            is_active=True,
            is_admin=True,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        print(f"✅ Admin user created: {name} ({email}) — ID: {user.id}")

    finally:
        db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create or promote a VisionAPI admin user")
    parser.add_argument("--email", required=True, help="Admin email address")
    parser.add_argument("--password", default=None, help="Password (required for new users)")
    parser.add_argument("--name", default="Admin", help="Display name (default: Admin)")
    parser.add_argument("--promote", action="store_true", help="Promote existing user to admin")
    args = parser.parse_args()

    create_or_promote_admin(
        email=args.email,
        password=args.password,
        name=args.name,
        promote=args.promote,
    )
