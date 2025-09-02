from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import db, models, schemas, security
from .security import get_db

router = APIRouter(prefix='/posts', tags=['posts'])

@router.get("/", response_model=List[schemas.PostOut])
def get_posts(db: Session = Depends(get_db)):
    posts = db.query(models.Post).order_by(models.Post.created_at.desc()).all()
    return posts



@router.post('/', response_model = schemas.PostOut)
def create_post(post: schemas.PostCreate,
                db: Session = Depends(get_db),
                current_user: models.User = Depends(security.get_current_user)):

    new_post = models.Post(title=post.title, content = post.content, author_id = current_user.id )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


# @router.get('/{post_id}', response_model = List[schemas.PostOut])
# def get_post(post_id: int, db: Session = Depends(get_db)):
#     post = db.query(models.Post).filter(models.Post.id == post_id).first()
#     if not post:
#         raise HTTPException(404, 'Post not found')
#     return post



@router.get("/{post_id}", response_model=schemas.PostOut)
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(404, "Post not found")
    return post


# Update post
@router.put("/{post_id}", response_model=schemas.PostOut)
def update_post(post_id: int, updated: schemas.PostCreate,
                db: Session = Depends(get_db),
                current_user: models.User = Depends(security.get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(404, "Post not found")
    if post.author_id != current_user.id:
        raise HTTPException(403, "Not authorized")
    post.title = updated.title
    post.content = updated.content
    db.commit()
    db.refresh(post)
    return post



# Delete post
@router.delete("/{post_id}")
def delete_post(post_id: int,
                db: Session = Depends(get_db),
                current_user: models.User = Depends(security.get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(404, "Post not found")
    if post.author_id != current_user.id:
        raise HTTPException(403, "Not authorized")
    db.delete(post)
    db.commit()
    return {"message": "Post deleted"}
    

    



