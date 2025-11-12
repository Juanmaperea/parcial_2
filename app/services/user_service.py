from app.repositories import user_repository
from app.models.user_model import User

def get_all_users(db):
    return user_repository.get_all(db)

def get_user(db, user_id):
    return user_repository.get_by_id(db, user_id)

def create_user(db, name, email):
    new_user = User(name=name, email=email)
    return user_repository.create(db, new_user)

def delete_user(db, user_id):
    return user_repository.delete(db, user_id)
