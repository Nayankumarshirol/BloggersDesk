"""Seed script to populate default blog categories. Run: python seed_categories.py"""
from app import create_app
from models import db, Category

app = create_app()

def seed_categories():
    default_categories = [
        'Technology', 'Lifestyle', 'Travel', 'Food & Recipes',
        'Health & Fitness', 'Business', 'Design', 'Programming',
        'Science', 'Entertainment', 'Education', 'Personal Development'
    ]
    with app.app_context():
        existing_names = {c.name for c in Category.query.all()}
        added = 0
        for name in default_categories:
            if name not in existing_names:
                db.session.add(Category(name=name))
                added += 1
        db.session.commit()
        print(f'Added {added} categories. Total: {Category.query.count()}')

if __name__ == '__main__':
    seed_categories()

