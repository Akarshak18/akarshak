from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import redis
import json
import secrets
from datetime import datetime, timedelta
from typing import Optional
import os

from src.auth.security import (
    verify_password, get_password_hash, create_access_token, 
    generate_api_key, SECRET_KEY, ALGORITHM
)
from src.auth.database import get_db, User, APIKey

# Initialize FastAPI app
app = FastAPI(
    title="ShankarAI",
    description="Advanced AI Chatbot Platform by Akarshak18",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Redis connection
redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)

# Pydantic models
class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    intent: str
    confidence: float
    timestamp: str

class UserRegister(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class UserProfile(BaseModel):
    username: str
    email: str
    api_key: str
    usage_limit: int
    usage_current: int
    created_at: str

# Utility functions
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        from jose import jwt
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials",
            )
        return username
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )

# Routes
@app.get("/")
async def root():
    return {"message": "Welcome to ShankarAI", "version": "1.0.0", "github": "Akarshak18"}

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest, current_user: str = Depends(get_current_user)):
    """Main chat endpoint for ShankarAI"""
    
    # Track usage
    usage_key = f"usage:{current_user}"
    current_usage = redis_client.incr(usage_key)
    if current_usage == 1:
        redis_client.expire(usage_key, 86400)  # 24 hours
    
    # Simple AI response logic (replace with your actual AI model)
    ai_response = f"Hello {current_user}! You said: '{request.message}'. This is ShankarAI responding."
    
    return ChatResponse(
        response=ai_response,
        intent="general",
        confidence=0.95,
        timestamp=datetime.utcnow().isoformat()
    )

@app.post("/api/auth/register")
async def register(user_data: UserRegister):
    """Register new user"""
    # In a real app, you'd save to database
    return {
        "message": "User registered successfully", 
        "username": user_data.username,
        "api_key": generate_api_key()
    }

@app.post("/api/auth/login")
async def login(user_data: UserLogin):
    """User login"""
    # Simple authentication (replace with database check)
    if user_data.email == "akarshak@shankarai.com" and user_data.password == "Ekaa@021123":
        access_token = create_access_token(
            data={"sub": "Akarshak18"}, 
            expires_delta=timedelta(days=30)
        )
        return {"access_token": access_token, "token_type": "bearer"}
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials",
    )

@app.get("/api/profile", response_model=UserProfile)
async def get_profile(current_user: str = Depends(get_current_user)):
    """Get user profile"""
    return UserProfile(
        username=current_user,
        email=f"{current_user.lower()}@shankarai.com",
        api_key="sk_shankarai_****************",
        usage_limit=1000,
        usage_current=redis_client.get(f"usage:{current_user}") or 0,
        created_at="2024-01-01T00:00:00Z"
    )

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy", 
        "service": "ShankarAI",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }

# Serve landing page
@app.get("/dashboard")
async def dashboard():
    return FileResponse("frontend/dashboard/index.html")

@app.get("/landing")
async def landing():
    return FileResponse("frontend/landing/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)