"""
BizForge Database Models
SQLAlchemy ORM models for User, SavedItem, Generation, and BrandProject
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base


class User(Base):
    """User model for authentication and profile"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    saved_items = relationship("SavedItem", back_populates="user", cascade="all, delete-orphan")
    generations = relationship("Generation", back_populates="user", cascade="all, delete-orphan")
    projects = relationship("BrandProject", back_populates="user", cascade="all, delete-orphan")


class SavedItem(Base):
    """Saved items (brand names, logos, content, etc.)"""
    __tablename__ = "saved_items"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    item_type = Column(String, nullable=False)  # brand_name, logo, content, sentiment
    content = Column(Text, nullable=False)
    item_metadata = Column(Text)  # JSON string for additional data (renamed from metadata)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="saved_items")


class Generation(Base):
    """AI generation history"""
    __tablename__ = "generations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    generation_type = Column(String, nullable=False)  # brand, logo, content, sentiment, chat
    prompt = Column(Text, nullable=False)
    result = Column(Text, nullable=False)
    model_used = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="generations")


class BrandProject(Base):
    """Complete brand projects with all assets"""
    __tablename__ = "brand_projects"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    project_name = Column(String, nullable=False)
    brand_name = Column(String)
    tagline = Column(String)
    logo_data = Column(Text)  # JSON or base64
    color_palette = Column(Text)  # JSON
    content = Column(Text)  # JSON with various content pieces
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="projects")
