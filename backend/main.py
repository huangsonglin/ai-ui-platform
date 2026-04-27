from fastapi import FastAPI
from api.run import router as run_router

app = FastAPI()
app.include_router(run_router, prefix="/run")
