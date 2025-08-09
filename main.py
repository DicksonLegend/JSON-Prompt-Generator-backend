from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import prompts

app = FastAPI()

# Allow requests from your frontend (localhost:3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include /prompt route
app.include_router(prompts.router)

@app.get("/")
async def root():
    return {"message": "Backend is running"}
