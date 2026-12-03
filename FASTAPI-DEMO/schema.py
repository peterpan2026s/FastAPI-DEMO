from enum import Enum
from pydantic import BaseModel, validator
from datetime import date

class GenreURLChoices(Enum):
    ROCK = 'rock'
    ELECTRONIC = 'electronic'
    METAL = 'metal'
    HIP_HOP = 'hip-hop'

class GenreChoices(Enum):
    ROCK = 'Rock'
    ELECTRONIC = 'Electronic'
    METAL = 'Metal'
    HIP_HOP = 'Hip-Hop'

class Album(BaseModel):
    title: str
    release_date: date

class BandBase(BaseModel):
    name: str
    genre: GenreChoices
    albums: list[Album] = []

# post接口创建数据类型
class BandCreate(BandBase):
    @validator('genre', pre=True)
    def title_case_gener(cls, value):
        return value.title()

# post接口返回数据类型
class BandWithID(BandBase):
    id: int