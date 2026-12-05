from fastapi import FastAPI, HTTPException, Path, Query, Depends
from model import GenreURLChoices, Album, BandCreate, Band
from typing import Annotated
from sqlmodel import Session, select
from contextlib import asynccontextmanager
from db import init_db, get_session

@asynccontextmanager
async def lifespan(app: FastAPI):   # 为fastapi定义lifespan事件：指定数据库启动事件
    init_db()
    yield


app = FastAPI(lifespan=lifespan)

BANDS = [
    {'id': 1, 'name': 'The Kinks', 'genre': 'Rock'},
    {'id': 2, 'name': 'Aphex Twin', 'genre': 'Electronic'},
    {'id': 3, 'name': 'Black Sabbath', 'genre': 'Metal', "albums": [
        {"title": "Master of Reality", "release_date": "1971-07-23"},
    ]},
    {'id': 4, 'name': 'Wu-Tang Clan', 'genre': 'Hip-Hop'},
]

@app.get('/bands')
async def bands(
    genre: GenreURLChoices | None = None,
    q: Annotated[str| None, Query(max_length=10)] = None,   # Query元数据注解：限制查询不超过10个字符
    session: Session = Depends(get_session),
) -> list[Band]:
    '''根据查询参数genre、q返回Band对象列表，如果无查询参数返回完整Band列表'''
    band_list = session.exec(select(Band)).all()

    if genre:
        band_list = [
            b for b in band_list if b.genre.value.lower() == genre.value
        ]

    if q:
        band_list = [
            b for b in band_list if q.lower() in b.name.lower()
        ] 

    return band_list
 
@app.get('/bands/{band_id}')
async def band(
    band_id: Annotated[int, Path(title="The Band ID")],    # Path元数据注解：指定band_id的title
    session: Session = Depends(get_session)
) -> Band:
    band = session.get(Band, band_id)   # 把所请求的表单实体和主键band_id写入会话
    if band is None:
        raise HTTPException(status_code=404, detail="Band not fount")
    return band

# @app.get('/bands/genre/{genre}')
# async def bands_for_genre(genre: GenreURLChoices) -> list[dict]:
#     return [
#         b for b in BANDS if b['genre'].lower() == genre.value
#     ]

@app.post('/bands')
async def create_band(
    band_data: BandCreate,
    session: Session = Depends(get_session)
) -> Band:
    band = Band(name=band_data.name, genre=band_data.genre)    # 获取提交的band信息
    session.add(band)   # 把提交的band写入会话
    if band_data.albums:
        for album in band_data.albums:
            album_obj = Album(
                title=album.title, release_date=album.release_date, band=band
            ) 
            session.add(album_obj)  # 把album写入会话
    session.commit()    # 把写入的信息提交至数据库表，生成Band表id
    session.refresh(band)   # 刷新数据库表，拉取带id完整的band数据
    return band

