"""
BizForge Main Application
FastAPI application with all routes and middleware
"""
from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import List
import os

from .config import settings
from .database import get_db, init_db
from .models import User, SavedItem, Generation, BrandProject
from .auth import (
    authenticate_user,
    create_access_token,
    get_password_hash,
    get_current_user
)
from .schemas import (
    UserCreate,
    UserLogin,
    Token,
    UserResponse,
    BrandGenerationRequest,
    LogoGenerationRequest,
    ContentGenerationRequest,
    SentimentAnalysisRequest,
    ChatRequest,
    SavedItemCreate,
    SavedItemResponse,
    BrandProjectCreate,
    BrandProjectUpdate,
    BrandProjectResponse
)
from .ai_service import ai_service

# Create FastAPI app
app = FastAPI(
    title="BizForge API",
    description="AI-Powered Branding Platform",
    version="1.0.0"
)

# Mount static files
static_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
templates_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "templates")

app.mount("/static", StaticFiles(directory=static_path), name="static")
templates = Jinja2Templates(directory=templates_path)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    init_db()


# ============================================================================
# FRONTEND ROUTES (HTML Pages)
# ============================================================================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Login page"""
    return templates.TemplateResponse("login.html", {"request": request})


@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    """Register page"""
    return templates.TemplateResponse("register.html", {"request": request})


@app.get("/brand-generator", response_class=HTMLResponse)
async def brand_generator_page(request: Request):
    """Brand name generator page"""
    return templates.TemplateResponse("brand_generator.html", {"request": request})


@app.get("/logo-studio", response_class=HTMLResponse)
async def logo_studio_page(request: Request):
    """Logo design studio page"""
    return templates.TemplateResponse("logo_studio.html", {"request": request})


@app.get("/content-ai", response_class=HTMLResponse)
async def content_ai_page(request: Request):
    """Content AI page"""
    return templates.TemplateResponse("content_ai.html", {"request": request})


@app.get("/sentiment", response_class=HTMLResponse)
async def sentiment_page(request: Request):
    """Sentiment analysis page"""
    return templates.TemplateResponse("sentiment.html", {"request": request})


@app.get("/chat", response_class=HTMLResponse)
async def chat_page(request: Request):
    """AI chat page"""
    return templates.TemplateResponse("chat.html", {"request": request})


@app.get("/saved", response_class=HTMLResponse)
async def saved_page(request: Request):
    """Saved items page"""
    return templates.TemplateResponse("saved.html", {"request": request})


# ============================================================================
# API ROUTES - Authentication
# ============================================================================

@app.post("/api/auth/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    # Check if user exists
    if db.query(User).filter(User.email == user_data.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    if db.query(User).filter(User.username == user_data.username).first():
        raise HTTPException(status_code=400, detail="Username already taken")
    
    # Create user
    user = User(
        email=user_data.email,
        username=user_data.username,
        hashed_password=get_password_hash(user_data.password)
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user


@app.post("/api/auth/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Login and get access token"""
    user = authenticate_user(db, form_data.username, form_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/api/auth/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    """Get current user info"""
    return current_user


# ============================================================================
# API ROUTES - AI Generation
# ============================================================================

@app.post("/api/generate/brand")
async def generate_brand(
    request: BrandGenerationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate brand names"""
    result = await ai_service.generate_brand_names(
        request.industry,
        request.keywords,
        request.style
    )
    
    # Save generation history
    generation = Generation(
        user_id=current_user.id,
        generation_type="brand",
        prompt=f"{request.industry} | {request.keywords}",
        result=str(result),
        model_used=result.get("model", "unknown")
    )
    db.add(generation)
    db.commit()
    
    return result


@app.post("/api/generate/logo")
async def generate_logo(
    request: LogoGenerationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate logo concept"""
    result = await ai_service.generate_logo_concept(
        request.brand_name,
        request.industry,
        request.style
    )
    
    # Save generation history
    generation = Generation(
        user_id=current_user.id,
        generation_type="logo",
        prompt=f"{request.brand_name} | {request.industry}",
        result=str(result),
        model_used=result.get("model", "unknown")
    )
    db.add(generation)
    db.commit()
    
    return result


@app.post("/api/generate/content")
async def generate_content(
    request: ContentGenerationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate marketing content"""
    result = await ai_service.generate_content(
        request.content_type,
        request.brand_name,
        request.topic,
        request.tone
    )
    
    # Save generation history
    generation = Generation(
        user_id=current_user.id,
        generation_type="content",
        prompt=f"{request.content_type} | {request.topic}",
        result=str(result),
        model_used=result.get("model", "unknown")
    )
    db.add(generation)
    db.commit()
    
    return result


@app.post("/api/analyze/sentiment")
async def analyze_sentiment(
    request: SentimentAnalysisRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Analyze sentiment"""
    result = await ai_service.analyze_sentiment(request.text)
    
    # Save generation history
    generation = Generation(
        user_id=current_user.id,
        generation_type="sentiment",
        prompt=request.text[:100],
        result=str(result),
        model_used=result.get("model", "unknown")
    )
    db.add(generation)
    db.commit()
    
    return result


@app.post("/api/chat")
async def chat(
    request: ChatRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """AI chat assistant"""
    result = await ai_service.chat(request.message, request.context)
    
    # Save generation history
    generation = Generation(
        user_id=current_user.id,
        generation_type="chat",
        prompt=request.message,
        result=str(result),
        model_used=result.get("model", "unknown")
    )
    db.add(generation)
    db.commit()
    
    return result


# ============================================================================
# API ROUTES - Saved Items
# ============================================================================

@app.post("/api/saved", response_model=SavedItemResponse, status_code=status.HTTP_201_CREATED)
async def save_item(
    item: SavedItemCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Save an item"""
    saved_item = SavedItem(
        user_id=current_user.id,
        item_type=item.item_type,
        content=item.content,
        item_metadata=item.item_metadata
    )
    
    db.add(saved_item)
    db.commit()
    db.refresh(saved_item)
    
    return saved_item


@app.get("/api/saved", response_model=List[SavedItemResponse])
async def get_saved_items(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all saved items for current user"""
    items = db.query(SavedItem).filter(SavedItem.user_id == current_user.id).all()
    return items


@app.delete("/api/saved/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_saved_item(
    item_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a saved item"""
    item = db.query(SavedItem).filter(
        SavedItem.id == item_id,
        SavedItem.user_id == current_user.id
    ).first()
    
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    db.delete(item)
    db.commit()
    
    return None


# ============================================================================
# API ROUTES - Brand Projects
# ============================================================================

@app.post("/api/projects", response_model=BrandProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(
    project: BrandProjectCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a brand project"""
    brand_project = BrandProject(
        user_id=current_user.id,
        **project.dict()
    )
    
    db.add(brand_project)
    db.commit()
    db.refresh(brand_project)
    
    return brand_project


@app.get("/api/projects", response_model=List[BrandProjectResponse])
async def get_projects(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all projects for current user"""
    projects = db.query(BrandProject).filter(BrandProject.user_id == current_user.id).all()
    return projects


@app.get("/api/projects/{project_id}", response_model=BrandProjectResponse)
async def get_project(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific project"""
    project = db.query(BrandProject).filter(
        BrandProject.id == project_id,
        BrandProject.user_id == current_user.id
    ).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    return project


@app.put("/api/projects/{project_id}", response_model=BrandProjectResponse)
async def update_project(
    project_id: int,
    project_update: BrandProjectUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a project"""
    project = db.query(BrandProject).filter(
        BrandProject.id == project_id,
        BrandProject.user_id == current_user.id
    ).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Update fields
    for field, value in project_update.dict(exclude_unset=True).items():
        setattr(project, field, value)
    
    db.commit()
    db.refresh(project)
    
    return project


@app.delete("/api/projects/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a project"""
    project = db.query(BrandProject).filter(
        BrandProject.id == project_id,
        BrandProject.user_id == current_user.id
    ).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    db.delete(project)
    db.commit()
    
    return None


# Health check
@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "ai_services": {
            "groq": ai_service.groq_client is not None,
            "huggingface": ai_service.hf_client is not None
        }
    }
