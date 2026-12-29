from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.dependencies import get_current_user, require_admin
from app.models.movie import Movie
from app.schemas.movie import MovieCreate, MovieOut

router = APIRouter(prefix="/api/movies", tags=["Movies"])

@router.post("", response_model=MovieOut, status_code=201,
             dependencies=[Depends(require_admin)])
def create_movie(data: MovieCreate, db: Session = Depends(get_db)):
    movie = Movie(**data.model_dump())
    db.add(movie)
    db.commit()
    db.refresh(movie)
    return movie

@router.get("", response_model=list[MovieOut],
            dependencies=[Depends(get_current_user)])
def list_movies(db: Session = Depends(get_db)):
    return db.scalars(select(Movie).order_by(Movie.id)).all()

@router.get("/{movie_id}", response_model=MovieOut,
            dependencies=[Depends(get_current_user)])
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = db.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie