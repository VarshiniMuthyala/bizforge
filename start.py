"""
BizForge Startup Script
Automatically starts the FastAPI server
"""
import uvicorn
import os
import sys

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 Starting BizForge Server...")
    print("=" * 60)
    print()
    print("📍 Server will be available at: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print()
    print("⚠️  Make sure you have configured your .env file with API keys!")
    print()
    print("=" * 60)
    print()
    
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )