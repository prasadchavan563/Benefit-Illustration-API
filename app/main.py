from fastapi import FastAPI
from app.api.routes import auth, illustration

app = FastAPI(title="Benefit Illustration API")

app.include_router(auth.router, prefix="/auth")
app.include_router(illustration.router, prefix="/illustration")