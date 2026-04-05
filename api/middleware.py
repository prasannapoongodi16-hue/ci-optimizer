# api/middleware.py

from fastapi import Request

async def log_requests(request: Request, call_next):
    print(f"Incoming request: {request.url}")
    response = await call_next(request)
    return response