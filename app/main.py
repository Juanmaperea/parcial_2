from fastapi import FastAPI
from app.controllers import user_controller
from app.database import Base, engine

# create tables (when the app starts)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI CRUD Example")
app.include_router(user_controller.router)
