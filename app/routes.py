from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
import secrets
from . import schemas, models, database

router = APIRouter()

# 1. CREATE: Bikin Short Link
@router.post("/shorten", response_model=schemas.URLInfo)
def create_short_url(url_data: schemas.URLCreate, db: Session = Depends(database.get_db)):
    short_code = secrets.token_urlsafe(3)
    db_url = models.URL(target_url=str(url_data.target_url), short_code=short_code)
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return db_url

# 2. READ (List): Lihat semua link 
@router.get("/urls", response_model=list[schemas.URLInfo])
def get_all_urls(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    urls = db.query(models.URL).offset(skip).limit(limit).all()
    return urls

# 3. READ (Redirect): Link asli
@router.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(database.get_db)):
    db_url = db.query(models.URL).filter(models.URL.short_code == short_code).first()
    
    if db_url and db_url.is_active:
        return RedirectResponse(url=db_url.target_url)
    elif db_url and not db_url.is_active:
        raise HTTPException(status_code=400, detail="Link ini sudah dinonaktifkan")
        
    raise HTTPException(status_code=404, detail="Link tidak ditemukan")

# 4. UPDATE: Edit Link
@router.put("/{short_code}", response_model=schemas.URLInfo)
def update_url(short_code: str, url_update: schemas.URLUpdate, db: Session = Depends(database.get_db)):
    db_url = db.query(models.URL).filter(models.URL.short_code == short_code).first()
    
    if db_url is None:
        raise HTTPException(status_code=404, detail="Link tidak ditemukan")
    
    if url_update.target_url:
        db_url.target_url = str(url_update.target_url)
    if url_update.is_active is not None:
        db_url.is_active = url_update.is_active
        
    db.commit()
    db.refresh(db_url)
    return db_url

# 5. DELETE: Hapus Link Permanen
@router.delete("/{short_code}")
def delete_url(short_code: str, db: Session = Depends(database.get_db)):
    db_url = db.query(models.URL).filter(models.URL.short_code == short_code).first()
    
    if db_url is None:
        raise HTTPException(status_code=404, detail="Link tidak ditemukan")
        
    db.delete(db_url)
    db.commit()
    return {"message": "Link berhasil dihapus"}