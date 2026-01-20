from ext import db,app
from models import Product,User

with app.app_context():
    db.drop_all()
    db.create_all()

    admin=User(username="admin",password="admin123", role="admin")
    db.session.add(admin)
    db.session.commit()

