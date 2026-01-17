from fastapi import FastAPI, HTTPException, status, Depends
from redis.asyncio import Redis
from dotenv import load_dotenv
import os
from sqlalchemy.orm import Session
from db import get_db, Product
from models import ProductResponse
from fastapi_cache.decorator import cache
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from contextlib import asynccontextmanager

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    r: Redis = Redis(
        host=os.getenv('REDIS_HOST'),
        port=os.getenv('REDIS_PORT'),
        password=os.getenv('REDIS_PASSWORD'),
        ssl=False,
        decode_responses=True
    )


    FastAPICache.init(
        RedisBackend(r),
        prefix="app"
    )

    yield

    await r.close()

app = FastAPI(lifespan=lifespan)

@app.get('/movies/{id}', response_model=ProductResponse)
@cache(expire=60)
async def get_movies_by_id(id: int, db: Session = Depends(get_db)):
    movie = db.query(Product).filter_by(id=id).first()

    if not movie: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='не знайдено все лежит аууууууууууууууууууу фікси')


    return movie