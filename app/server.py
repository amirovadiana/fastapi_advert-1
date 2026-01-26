import crud
from decimal import Decimal
from fastapi import FastAPI, Query
from sqlalchemy import select
from models import Advertisement
from lifespan import lifespan
from dependency import SessionDependency

from schema import (
    CreateAdvertRequest, IdResponse, GetAdvertResponse,
    SearchAdvertResponse, UpdateAdvertRequest, UpdateAdvertResponse
)


app = FastAPI(
    title='Advertisements',
    description='This is a buying and selling notice board',
    version=1.0,
    lifespan=lifespan
)


@app.post('/advertisement', response_model=IdResponse)
async def create_advert(session: SessionDependency, item: CreateAdvertRequest):
    
    advert = Advertisement(
        title = item.title,
        description = item.description,
        price = item.price,
        author = item.author
    )
    await crud.add_advert(session, advert)
    return advert.id_dict


@app.get('/advertisement/{advertisement_id}', response_model=GetAdvertResponse)
async def get_advert(session: SessionDependency, advertisement_id: int):

    advert = await crud.get_advert_by_id(session, Advertisement, advertisement_id)
    return advert.dict


@app.get('/advertisement', response_model=SearchAdvertResponse)
async def search_advert(session: SessionDependency,
                        title: str = Query(None, min_length=1, max_length=150),
                        description: str = Query(None, min_length=1, max_length=500),
                        price: Decimal = Query(None, ge=0.01, max_digits=10, decimal_places=2),
                        author: str = Query(None, min_length=1, max_length=80)):
    
    query = select(Advertisement)
    if title:
        query = query.where(Advertisement.title.ilike(f"%{title}%"))
    if description:
        query = query.where(Advertisement.description.ilike(f"%{description}%"))
    if author:
        query = query.where(Advertisement.author.ilike(f"%{author}%"))
    if price:
        query = query.where(Advertisement.price == price)

    adverts = await session.scalars(query.limit(100))
    return  {"adverts": [advert.dict for advert in adverts]}


@app.patch('/advertisement/{advertisement_id}', response_model=UpdateAdvertResponse)
async def update_advert(session: SessionDependency, advertisement_id: int, item: UpdateAdvertRequest):

    advert_dict = item.model_dump(exclude_unset=True)
    advert = await crud.get_advert_by_id(session, Advertisement, advertisement_id)
    for key, value in advert_dict.items():
        setattr(advert, key, value)
    await crud.update_advert_in_db(session, advert)
    return advert.dict


@app.delete('/advertisement/{advertisement_id}', response_model=IdResponse)
async def delete_advert(session: SessionDependency, advertisement_id: int):

    advert = await crud.get_advert_by_id(session, Advertisement, advertisement_id)
    await crud.delete_advert(session, advert)
    return {'id': advertisement_id}
