from fastapi import FastAPI

from app.routes.analyze import router as analyze_router

app = FastAPI(title="MyFinBud API", version="0.1.0")
app.include_router(analyze_router)

