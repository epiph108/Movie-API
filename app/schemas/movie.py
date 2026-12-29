from pydantic import BaseModel, ConfigDict, Field

class MovieCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200, examples=["Inception"])
    director: str = Field(min_length=1, max_length=100, examples=["Christopher Nolan"])
    genre: str = Field(min_length=1, max_length=50, examples=["Sci-Fi"])
    release_year: int = Field(ge=1888, le=2100, examples=[2010])
    description: str = Field(min_length=1, max_length=2000, examples=["A dream heist."])

class MovieOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    director: str
    genre: str
    release_year: int
    description: str
    poster: str | None