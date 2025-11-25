from fastapi import FastAPI, Depends
from . database import engine , SessionLokal
from . schemas import Blog
from . import models
from sqlalchemy.orm import Session


app = FastAPI()




models.Base.metadata.create_all(engine)

def get_db():
    db = SessionLokal()
    try:
        yield db
    finally:
        db.close()




@app.post("/blog")
async def create_blog(request: Blog ,db:Session = Depends(get_db)):
    new_blog = models.Blog(title = request.title , body= request.body)
    db.add(new_blog)
    db.commit()
    db.refresh()
    return new_blog
