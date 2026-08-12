from sqlalchemy.orm import Session
from sqlalchemy import or_
from . import models, schemas
from datetime import datetime

def get_advertisement(db: Session, advertisement_id: int):
    return db.query(models.Advertisement).filter(models.Advertisement.id == advertisement_id).first()

def get_advertisements(db: Session, skip: int = 0, limit: int = 100, **filters):
    query = db.query(models.Advertisement)
    
    # Применяем фильтры
    if filters.get('title'):
        query = query.filter(models.Advertisement.title.ilike(f"%{filters['title']}%"))
    if filters.get('description'):
        query = query.filter(models.Advertisement.description.ilike(f"%{filters['description']}%"))
    if filters.get('price'):
        query = query.filter(models.Advertisement.price == filters['price'])
    if filters.get('author'):
        query = query.filter(models.Advertisement.author.ilike(f"%{filters['author']}%"))
    
    return query.offset(skip).limit(limit).all()

def create_advertisement(db: Session, advertisement: schemas.AdvertisementCreate):
    db_advertisement = models.Advertisement(
        title=advertisement.title,
        description=advertisement.description,
        price=advertisement.price,
        author=advertisement.author,
        created_at=datetime.utcnow()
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