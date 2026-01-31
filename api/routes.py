from fastapi import APIRouter
from api.models import BrowserCommand

router = APIRouter()

@router.post("/browser/command")
def browser_command(cmd: BrowserCommand):
    from main import executor
    return executor.execute(cmd)
