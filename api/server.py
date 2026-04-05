# api/server.py

from fastapi import FastAPI
from api.routes import router
from api.middleware import log_requests

app = FastAPI(title="CI Optimizer OpenEnv")

app.middleware("http")(log_requests)

app.include_router(router)