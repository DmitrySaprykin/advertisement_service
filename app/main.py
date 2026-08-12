from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import List, Optional
import os
import time

from . import models, schemas, crud

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/advertisements")

# Функция для создания engine с повторными попытками
def create_db_engine(url, max_retries=10, delay=2):
    for attempt in range(max_retries):
        try:
            engine = create_engine(url)
            # Проверяем подключение
            with engine.connect() as conn:
                pass
            print(f"Successfully connected to database on attempt {attempt + 1}")
            return engine
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"Database connection attempt {attempt + 1} failed: {e}")
                print(f"Retrying in {delay} seconds...")
                time.sleep(delay)
            else:
                print(f"Failed to connect to database after {max_retries} attempts")
                raise e

engine = create_db_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Advertisement Service")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/advertisement", response_model=schemas.AdvertisementResponse)
def create_advertisement(advertisement: schemas.AdvertisementCreate, db: Session = Depends(get_db)):
    """Создание нового объявления"""
    return crud.create_advertisement(db=db, advertisement=advertisement)

@app.patch("/advertisement/{advertisement_id}", response_model=schemas.AdvertisementResponse)
def update_advertisement(advertisement_id: int, advertisement: schemas.AdvertisementUpdate, db: Session = Depends(get_db)):
    """Обновление объявления по ID"""
    db_advertisement = crud.update_advertisement(db, advertisement_id, advertisement)
    if db_advertisement is None:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return db_advertisement

@app.delete("/advertisement/{advertisement_id}")
def delete_advertisement(advertisement_id: int, db: Session = Depends(get_db)):
    """Удаление объявления по ID"""
    success = crud.delete_advertisement(db, advertisement_id)
    if not success:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return {"message": "Advertisement deleted successfully"}

@app.get("/advertisement/{advertisement_id}", response_model=schemas.AdvertisementResponse)
def get_advertisement(advertisement_id: int, db: Session = Depends(get_db)):
    """Получение объявления по ID"""
    db_advertisement = crud.get_advertisement(db, advertisement_id)
    if db_advertisement is None:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return db_advertisement

@app.get("/advertisement", response_model=List[schemas.AdvertisementResponse])
def search_advertisements(
    title: Optional[str] = Query(None, description="Поиск по заголовку"),
    description: Optional[str] = Query(None, description="Поиск по описанию"),
    price: Optional[float] = Query(None, description="Точная цена"),
    author: Optional[str] = Query(None, description="Поиск по автору"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Поиск объявлений по параметрам"""
    filters = {
        'title': title,
        'description': description,
        'price': price,
        'author': author
    }
    advertisements = crud.get_advertisements(db, skip=skip, limit=limit, **filters)
    return advertisements