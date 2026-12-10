from contextlib import asynccontextmanager
from database import database
from fastapi import FastAPI
from routers.articleRouters import router as article_router
from routers.userRouters import router as user_router

async def lifespan(app : FastAPI):
	await database.connect()
	yield
	await database.disconnect()

app = FastAPI(lifespan=lifespan)

app.include_router(article_router)
app.include_router(user_router)




#configuration
#database setup


#write query