from fastapi import FastAPI

from routers.router import router


app = FastAPI(
    title="Simple Product API",
    version="1.0.0"
)

app.include_router(router)