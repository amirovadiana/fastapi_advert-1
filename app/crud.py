from models import ORM_CLS, ORM_OBJ
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException


async def get_advert_by_id(session: AsyncSession, orm_cls: ORM_CLS, element_id: int) -> ORM_OBJ:
    orm_obj = await session.get(orm_cls, element_id)
    if orm_obj is None:
        raise HTTPException(404, 'Advertisement not found')
    return orm_obj


async def add_advert(session: AsyncSession, element: ORM_OBJ):
    session.add(element)
    try:
        await session.commit()
    except IntegrityError as err:
        raise HTTPException(409, 'Advertisement already exists')
    

async def update_advert_in_db(session: AsyncSession, element: ORM_OBJ):
    await session.commit()
    await session.refresh(element)


async def delete_advert(session: AsyncSession, element: ORM_OBJ):
    await session.delete(element)
    await session.commit()
