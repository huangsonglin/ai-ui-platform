from fastapi import APIRouter
from services.run_service import RunService

router = APIRouter()

@router.post("/")
def run():
    return RunService().run()
