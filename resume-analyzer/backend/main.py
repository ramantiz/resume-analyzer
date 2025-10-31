from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import analyze, rewrite

app = FastAPI(title="AI Resume Analyzer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analyze.router, prefix="/api/analyze", tags=["Analyze"])
app.include_router(rewrite.router, prefix="/api/rewrite", tags=["Rewrite"])

@app.get("/api/health")
def health_check():
    return {"status": "ok"}