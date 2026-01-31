from fastapi import FastAPI
from browser.manager import BrowserManager
from browser.executor import BrowserExecutor
from api.routes import router

app = FastAPI()

manager = BrowserManager()
executor = BrowserExecutor(manager)

app.include_router(router)
