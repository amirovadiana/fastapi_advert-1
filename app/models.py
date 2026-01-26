import datetime
import config

from decimal import Decimal
from sqlalchemy import DateTime, Integer, String, DECIMAL, func
from sqlalchemy.ext.asyncio import (AsyncAttrs, async_sessionmaker, create_async_engine)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

engine = create_async_engine(config.PG_DSN)
Session = async_sessionmaker(bind=engine, expire_on_commit=False)

class Base(DeclarativeBase, AsyncAttrs):

    @property
    def id_dict(self):
        return {'id': self.id}
    

class Advertisement(Base):

    __tablename__ = 'advertisements'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, index=True)
    description: Mapped[str] = mapped_column(String)
    price: Mapped[Decimal] = mapped_column(DECIMAL, nullable=False, index=True)
    author: Mapped[str] = mapped_column(String, nullable=False, index=True)
    date_create: Mapped[datetime.datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
    )


    @property
    def dict(self):
        return{
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'price': self.price,
            'author': self.author,
            'date_create': self.date_create
        }
    

async def init_orm():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def close_orm():
    await engine.dispose()

ORM_OBJ = Advertisement
ORM_CLS = type[Advertisement]
