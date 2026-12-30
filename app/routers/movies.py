from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.dependencies import get_current_user, require_admin
from app.models.movie import Movie
from app.schemas.movie import MovieCreate, MovieOut,  MovieUpdate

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

def find_movie(movie_id: int, db: Session) -> Movie:
    movie = db.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


def save_changes(movie: Movie, changes: dict, db: Session) -> Movie:
    for field, value in changes.items():
        setattr(movie, field, value)
    db.commit()
    db.refresh(movie)
    return movie

@router.put("/{movie_id}", response_model=MovieOut,
            dependencies=[Depends(require_admin)])
def replace_movie(movie_id: int, data: MovieCreate, db: Session = Depends(get_db)):
    movie = find_movie(movie_id, db)
    return save_changes(movie, data.model_dump(), db)

@router.patch("/{movie_id}", response_model=MovieOut,
              dependencies=[Depends(require_admin)])
def update_movie(movie_id: int, data: MovieUpdate, db: Session = Depends(get_db)):
    movie = find_movie(movie_id, db)
    return save_changes(movie, data.model_dump(exclude_unset=True), db)

@router.delete("/{movie_id}", status_code=204,
               dependencies=[Depends(require_admin)])
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = find_movie(movie_id, db)
    db.delete(movie)
    db.commit()