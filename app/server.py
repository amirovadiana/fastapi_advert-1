import crud
from fastapi import FastAPI
from sqlalchemy import select
from models import Advertisement
from lifespan import lifespan
from dependency import SessionDependency

from schema import (
    CreateArvertRequest, IdResponse, GetAdvertResponse,
    SearchAdvertResponse, UpdateArvertRequest
)


app = FastAPI(
    title='Advertisements',
    description='This is a buying and selling notice board',
    version=1.0,
    lifespan=lifespan
)


@app.post('/advertisement', response_model=IdResponse)
async def create_advert(session: SessionDependency, item: CreateArvertRequest):
    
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
async def search_advert(session: SessionDependency, title: str = None, author: str = None):

    query = select(Advertisement)
    if title is None:
        query = query.where(Advertisement.author == author)
    else:
        query = query.where(Advertisement.title == title)
    query = query.limit(100)
    adverts = await session.scalars(query)
    return {'adverts': [advert.id for advert in adverts]}


@app.patch('/advertisement/{advertisement_id}', response_model=IdResponse)
async def search_advert(session: SessionDependency, advertisement_id: int, item: UpdateArvertRequest):

    advert = await crud.get_advert_by_id(session, Advertisement, advertisement_id)
    update_payload = item.model_dump(exclude_unset=True)
    for key, value in update_payload.items():
        setattr(advert, key, value)
    await crud.add_advert(session, advert)
    return {'id': advertisement_id}


@app.delete('/advertisement/{advertisement_id}', response_model=IdResponse)
async def delete_advert(session: SessionDependency, advertisement_id: int):

    advert = await crud.get_advert_by_id(session, Advertisement, advertisement_id)
    await crud.delete_advert(session, advert)
    return {'id': advertisement_id}
