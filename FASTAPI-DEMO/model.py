from enum import Enum
from pydantic import BaseModel, validator
from datetime import date
from sqlmodel import SQLModel, Field, Relationship

class GenreURLChoices(Enum):    # 限制路径参数的枚举
    ROCK = 'rock'
    ELECTRONIC = 'electronic'
    METAL = 'metal'
    HIP_HOP = 'hip-hop'

class GenreChoices(Enum):   # 限制查询参数的枚举
    ROCK = 'Rock'
    ELECTRONIC = 'Electronic'
    METAL = 'Metal'
    HIP_HOP = 'Hip-Hop'

class AlbumBase(SQLModel):  # Album表基础字段
    title: str
    release_date: date
    band_id : int | None = Field(default=None, foreign_key="band.id")    # 可为空，关联Band表

class Album(AlbumBase, table=True):    # Album表创建
    id: int = Field(default=None, primary_key=True)
    band: "Band" = Relationship(back_populates="albums")    # Band映射：查albums时同时查Band

class BandBase(SQLModel):   #   Band表基础字段
    name: str
    genre: GenreChoices


class BandCreate(BandBase):    # 用于post请求
    albums: list[AlbumBase] | None = None

    @validator('genre', pre=True)
    def title_case_gener(cls, value):
        return value.title()


class Band(BandBase, table=True):   # Band表创建
    id: int = Field(default=None, primary_key=True)
    albums: list[Album] = Relationship(back_populates="band")     # Album映射：查band时同时查albums
    date_formed: date | None