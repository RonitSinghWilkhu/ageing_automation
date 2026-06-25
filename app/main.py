from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.ageing import router as ageing_router


app = FastAPI(
    title="Ageing Report API"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(
    ageing_router,
    tags=["Ageing Report"]
)


@app.get("/")
def home():
    return {
        "message": "Ageing Report API Running"
    }