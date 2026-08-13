from sqlalchemy.orm import Session
from . import models, schemas, auth
from datetime import datetime

# User CRUD
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_all_users(db: Session):
    """Получение всех пользователей"""
    return db.query(models.User).all()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        password_hash=hashed_password,
        group=user.group
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user: schemas.UserUpdate):
    db_user = get_user(db, user_id)
    if db_user:
        update_data = user.dict(exclude_unset=True)
        if 'password' in update_data:
            update_data['password_hash'] = auth.get_password_hash(update_data.pop('password'))
        for key, value in update_data.items():
            setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    db_user = get_user(db, user_id)
    if db_user:
        db.delete(db_user)
        db.commit()
        return True
    return False

# Advertisement CRUD
def get_advertisement(db: Session, advertisement_id: int):
    return db.query(models.Advertisement).filter(models.Advertisement.id == advertisement_id).first()

def get_advertisements(db: Session, skip: int = 0, limit: int = 100, **filters):
    query = db.query(models.Advertisement)
    
    if filters.get('title'):
        query = query.filter(models.Advertisement.title.ilike(f"%{filters['title']}%"))
    if filters.get('description'):
        query = query.filter(models.Advertisement.description.ilike(f"%{filters['description']}%"))
    if filters.get('price'):
        query = query.filter(models.Advertisement.price == filters['price'])
    if filters.get('author'):
        query = query.filter(models.Advertisement.author.ilike(f"%{filters['author']}%"))
    
    return query.offset(skip).limit(limit).all()

def create_advertisement(db: Session, advertisement: schemas.AdvertisementCreate, owner_id: int):
    db_advertisement = models.Advertisement(
        title=advertisement.title,
        description=advertisement.description,
        price=advertisement.price,
        author=advertisement.author,
        created_at=datetime.utcnow(),
        owner_id=owner_id
    )
    db.add(db_advertisement)
    db.commit()
    db.refresh(db_advertisement)
    return db_advertisement

def update_advertisement(db: Session, advertisement_id: int, advertisement: schemas.AdvertisementUpdate):
    db_advertisement = get_advertisement(db, advertisement_id)
    if db_advertisement:
        update_data = advertisement.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_advertisement, key, value)
        db.commit()
        db.refresh(db_advertisement)
    return db_advertisement

def delete_advertisement(db: Session, advertisement_id: int):
    db_advertisement = get_advertisement(db, advertisement_id)
    if db_advertisement:
        db.delete(db_advertisement)
        db.commit()
        return True
    return False