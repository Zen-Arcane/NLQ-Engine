from fastapi import FastAPI
from .api import userRoutes,authenticationRoute,sqlGeneratorRoute,chatRoute
from .db.database import admin_engine,user_engine,Base
from . import models
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(admin_engine)


app.include_router(userRoutes.router)
app.include_router(authenticationRoute.router)
app.include_router(sqlGeneratorRoute.router)
app.include_router(chatRoute.router)
    


    
    