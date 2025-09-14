from fastapi import FastAPI
from .routes.search import router as search_router
from .routes.prefs import router as prefs_router
from .routes.products import router as products_router
from .routes.saves import router as saves_router
from .routes.alerts import router as alerts_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Pikkie API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app = FastAPI(title="Pikkie API", version="0.1.0")

app.include_router(search_router, tags=["search"])
app.include_router(prefs_router, tags=["prefs"])
app.include_router(products_router, tags=["products"])
app.include_router(saves_router, tags=["saves"])
app.include_router(alerts_router, tags=["alerts"])
