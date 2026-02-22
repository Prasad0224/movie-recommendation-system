from pydantic import BaseModel, Field
from typing import Annotated

class SimilarMovies(BaseModel):
    movie_name: Annotated[str, Field(..., description="Movie title")]
    top_n: Annotated[int, Field(..., gt=0, lt=21)]