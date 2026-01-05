from fastapi import FastAPI, Depends , status ,Response, HTTPException
from  database import engine , SessionLokal
from  schemas import Blog,BlogResponse, User
import models
from sqlalchemy.orm import Session
from typing import List


app = FastAPI()




models.Base.metadata.create_all(engine)

def get_db():
    db = SessionLokal()
    try:
        yield db
    finally:
        db.close()




@app.get("/blog", response_model=List[BlogResponse])
async def all(db:Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs

@app.get("/blog/{id}",status_code=200)
async def show( id:int, response : Response ,db:Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"blog with id {id} not found")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"detail":f"blog with id={id} not found"}
    return blog

@app.post("/blog")
async def create_blog(request: Blog ,db:Session = Depends(get_db)):
    new_blog = models.Blog(title = request.title , body= request.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@app.delete("/blog/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def destroy(id:int,db:Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"blog with id {id} not found")
    else:
        blog.delete(synchronize_session=False)
        db.commit()
    return "deleted"
    
@app.put("/blog/{id}", status_code=status.HTTP_202_ACCEPTED, response_model=BlogResponse)
async def update(id : int, request: Blog, db:Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"blog with id {id} not found")
    else:
        blog.update(
            request.dict(exclude_unset=True),
            synchronize_session=False
        )

    db.commit()

    return blog.first()


@app.post("/user")
async def create_user(request: User ,db:Session = Depends(get_db)):
    new_user = models.User(name = request.name , email= request.email, password=request.password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user





