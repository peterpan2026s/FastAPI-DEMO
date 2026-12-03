from typing import Annotated, get_type_hints, get_origin, get_args
from functools import wraps

def check_value_range(func):
    @wraps(func)
    def wrapped(x):
        type_hints = get_type_hints(func, include_extras=True)
        hint = type_hints["x"]
        if get_origin(hint) is Annotated:
            hint_type, *hint_args = get_args(hint)
            low,high = hint_args[0]
            if not low <= x <= high:
                raise ValueError(f"{x}falls outside boundary {low}-{high}")
        return func(x)
    return wrapped

@check_value_range
def double(x: Annotated[int, (0,100)]) -> int:
    return x * 2

result = double(2)
print(result)


# from fastapi import FastAPI, HTTPException, Path, Query
# from schema import GenreURLChoices, BandBase, BandCreate, BandWithID
# from typing import Annotated

# app = FastAPI()

# BANDS = [
#     {'id': 1, 'name': 'The Kinks', 'genre': 'Rock'},
#     {'id': 2, 'name': 'Aphex Twin', 'genre': 'Electronic'},
#     {'id': 3, 'name': 'Black Sabbath', 'genre': 'Metal', "albums": [
#         {"title": "Master of Reality", "release_date": "1971-07-23"},
#     ]},
#     {'id': 4, 'name': 'Wu-Tang Clan', 'genre': 'Hip-Hop'},
# ]

# @app.get('/bands')
# async def bands(
#     genre: GenreURLChoices | None = None,
#     # has_albums: bool = False
#     q: Annotated[str| None, Query(max_length=10)] = None,
#     ) -> list[BandWithID]:
#     band_list = [BandWithID(**b) for b in BANDS]

#     if genre:
#         band_list = [
#             b for b in band_list if b.genre.value.lower() == genre.value
#         ]
#     # if has_albums:
#     #     band_list = [b for b in band_list if len(b.albums) > 0]
#     if q:
#         band_list = [
#             b for b in band_list if q.lower() in b.name.lower()
#         ] 

#     return band_list
 
# @app.get('/bands/{band_id}')
# async def band(band_id: int) -> BandWithID:
#     band = next((BandWithID(**b) for b in BANDS if b['id'] == band_id), None) 
#     if band is None:
#         raise HTTPException(status_code=404, detail="Band not fount")
#     return band

# @app.get('/bands/genre/{genre}')
# async def bands_for_genre(genre: GenreURLChoices) -> list[dict]:
#     return [
#         b for b in BANDS if b['genre'].lower() == genre.value
#     ]

# @app.post('/bands')
# async def create_band(band_data: BandCreate) -> BandWithID:
#     id = BANDS[-1]['id'] + 1
#     band = BandWithID(id=id, **band_data.model_dump()).model_dump()
#     BANDS.append(band)
#     return band