from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.routes import health, issues, triage  # ✅ make sure this matches your real path

app = FastAPI(title="AI Bug Triage API")

# ✅ 1. Add CORS middleware BEFORE including any routers
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # <-- temporarily allow all origins to debug
    allow_credentials=True,
    allow_methods=["*"],  # includes OPTIONS
    allow_headers=["*"],
)

# ✅ 2. Include routers
app.include_router(health.router)
app.include_router(issues.router)
app.include_router(triage.router)

@app.get("/")
def root():
    return {"message": "AI Bug Triage API is running 🚀"}
