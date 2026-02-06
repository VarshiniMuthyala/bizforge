"""
BizForge Pydantic Schemas
Request and response models for API validation
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime


# Auth Schemas
class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    created_at: datetime
    
    class Config:
        from_attributes = True


# Brand Generation Schemas
class BrandGenerationRequest(BaseModel):
    industry: str = Field(..., min_length=2)
    keywords: str = Field(..., min_length=2)
    style: str = "modern"


class LogoGenerationRequest(BaseModel):
    brand_name: str = Field(..., min_length=2)
    industry: str
    style: str = "modern"


class ContentGenerationRequest(BaseModel):
    content_type: str = Field(..., pattern="^(tagline|description|social|email)$")
    brand_name: str
    topic: str
    tone: str = "professional"


class SentimentAnalysisRequest(BaseModel):
    text: str = Field(..., min_length=5)


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    context: Optional[str] = None


# Saved Items Schemas
class SavedItemCreate(BaseModel):
    item_type: str
    content: str
    item_metadata: Optional[str] = None


class SavedItemResponse(BaseModel):
    id: int
    item_type: str
    content: str
    item_metadata: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


# Project Schemas
class BrandProjectCreate(BaseModel):
    project_name: str = Field(..., min_length=2)
    brand_name: Optional[str] = None
    tagline: Optional[str] = None
    logo_data: Optional[str] = None
    color_palette: Optional[str] = None
    content: Optional[str] = None


class BrandProjectUpdate(BaseModel):
    project_name: Optional[str] = None
    brand_name: Optional[str] = None
    tagline: Optional[str] = None
    logo_data: Optional[str] = None
    color_palette: Optional[str] = None
    content: Optional[str] = None


class BrandProjectResponse(BaseModel):
    id: int
    project_name: str
    brand_name: Optional[str]
    tagline: Optional[str]
    logo_data: Optional[str]
    color_palette: Optional[str]
    content: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
