from fastapi import FastAPI
from app.route.router import router

app = FastAPI(title='Docker Course api')

app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}