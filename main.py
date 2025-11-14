from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Request
from starlette.middleware.sessions import SessionMiddleware
from fastapi.responses import Response
import uvicorn
from routers import router

app = FastAPI(title="basicapi")

app.include_router(router)

app.add_middleware(SessionMiddleware, secret_key="teste")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    
    if request.url.path in ["/docs", "/openapi.json", "/redoc"]:
        response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; img-src 'self' data: https://fastapi.tiangolo.com"
    else:
        response.headers["Content-Security-Policy"] = "default-src 'self'"
    
    return response


if __name__ == "__main__":
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=3002,
        log_level="info"
    )
