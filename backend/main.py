from fastapi import FastAPI
from backend.api.routes import alertRoutes, voiceRoutes
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.include_router(alertRoutes.router)
app.include_router(voiceRoutes.router)

@app.get("/")
def home():
    return {"message": "Emergency Backend Running 🚀"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)