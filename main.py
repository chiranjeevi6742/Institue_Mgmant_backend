import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client
from dotenv import load_dotenv

# 1. Load Environment Variables
load_dotenv()

# Import Routers
from routers import payments

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")

# 2. Initialize FastAPI App
app = FastAPI(title="Institute Management Backend")
app.include_router(payments.router)

# 3. CORS Configuration
origins = [
    FRONTEND_URL,
    "http://localhost:3001", # Fallback if 3000 is taken
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 4. Initialize Supabase Client
try:
    if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
        print("Warning: Restricting DB access. SUPABASE_URL or SUPABASE_SERVICE_KEY not set.")
        supabase: Client = None
    else:
        supabase: Client = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)
        print("Supabase Client Initialized Successfully")
except Exception as e:
    print(f"Failed to initialize Supabase: {e}")
    supabase = None

# 5. Health Check Endpoint
@app.get("/")
def health_check():
    db_status = "connected" if supabase else "disconnected"
    return {
        "status": "ok",
        "service": "Institute Management API",
        "database": db_status
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
