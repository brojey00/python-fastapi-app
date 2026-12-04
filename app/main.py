from fastapi import FastAPI

from .config import settings

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
    telemetry={"logs": False},
)

#home endpoint
@app.get("/")
def root():
    return {"message": "Bonjour de Brojey - version 2"}


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/medicine")
def medicine():
    return {"message": "medicine endpoint is active"}
