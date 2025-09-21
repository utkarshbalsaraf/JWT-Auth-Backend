from fastapi import FastAPI
import uvicorn
from routes import refresh_token_route, register_route,login_route,verify_token_route
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "https://yourdomain.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def health_check():
    return {"status": "ok"}

app.include_router(register_route.router,
    prefix="/api",
    tags=["register"]
)

app.include_router(login_route.router,
    prefix="/api",
    tags=["login"]
)

app.include_router(refresh_token_route.router,
    prefix="/api",
    tags=["refresh_token"]
)

app.include_router(verify_token_route.router,
    prefix="/api",
    tags=["verify_token"]
)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
