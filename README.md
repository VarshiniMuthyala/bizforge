# BizForge - AI-Powered Branding Platform

<div align="center">

![BizForge](https://img.shields.io/badge/BizForge-AI%20Branding-f4c430?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?style=for-the-badge&logo=fastapi)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Build Your Brand with AI** • From naming to logo design, content creation to sentiment analysis

[Quick Start](#-quick-start) • [Features](#-features) • [Documentation](#-documentation) • [API Reference](API.md)

</div>

---

## 🎯 Overview

BizForge is a complete, production-ready AI-powered branding platform that helps entrepreneurs and creators build memorable brand identities. Powered by cutting-edge AI models (Groq LLaMA 3.3 70B & Hugging Face), BizForge provides everything you need to create a professional brand.

### What You Get

- ✨ **AI Brand Name Generator** - Trend-aware, memorable names
- 🎨 **Logo Design Studio** - Complete visual identity concepts
- 📝 **Content AI** - Marketing copy that converts
- 📊 **Sentiment Analyzer** - Optimize your messaging
- 💬 **AI Brand Strategist** - Personal branding consultant
- 💾 **Save & Export** - Keep all your brand assets

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- [Groq API Key](https://console.groq.com) (free)
- [Hugging Face Token](https://huggingface.co/settings/tokens) (free)

### Installation

```bash
# 1. Clone or navigate to the project
cd bizforge

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Configure environment
cp .env.example .env
# Edit .env with your API keys

# 6. Run the application
python start.py
```

### Access the Application

- **Web App**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

---

## ✨ Features

### 🎯 Brand Name Generator
Generate unique, memorable brand names powered by AI. Specify your industry, keywords, and style to get perfectly tailored suggestions.

**Key Features:**
- Multiple style options (modern, playful, professional, creative, tech)
- Industry-specific suggestions
- Instant availability checks
- Save favorite names

### 🎨 Logo & Visual Identity
Create complete logo concepts with colors, typography, and design guidelines.

**Key Features:**
- AI-generated logo concepts
- Color palette generation
- Typography recommendations
- Symbol and icon ideas
- Export-ready designs

### 📝 Content Studio
Generate marketing content that converts—taglines, descriptions, social posts, and emails.

**Key Features:**
- Multiple content types (tagline, description, social, email)
- Tone control (professional, casual, enthusiastic, etc.)
- Copy-to-clipboard functionality
- Content history

### 📊 Sentiment Analyzer
Predict audience reactions and optimize your messaging for maximum impact.

**Key Features:**
- Real-time sentiment analysis
- Confidence scoring
- Visual feedback
- Optimization suggestions

### 💬 AI Brand Strategist
Chat with an AI branding expert for strategic insights and creative direction.

**Key Features:**
- Context-aware conversations
- Strategic recommendations
- Creative brainstorming
- Instant feedback

---

## 🏗️ Architecture

### Backend Stack
- **Framework**: FastAPI 0.109
- **Database**: SQLAlchemy with SQLite (easily upgradable to PostgreSQL)
- **Authentication**: JWT with bcrypt password hashing
- **AI Services**: 
  - Groq (LLaMA 3.3 70B) for generation
  - Hugging Face for sentiment analysis
- **Validation**: Pydantic schemas

### Frontend Stack
- **HTML5** with Jinja2 templates
- **CSS3** with custom design system
- **Vanilla JavaScript** with Fetch API
- **Design**: Black + Yellow Gold theme
- **Fonts**: Outfit, JetBrains Mono

### Database Models
1. **User** - Authentication and profiles
2. **SavedItem** - Saved brand assets
3. **Generation** - AI generation history
4. **BrandProject** - Complete brand projects

---

## 📁 Project Structure

```
bizforge/
├── backend/
│   ├── __init__.py
│   ├── main.py           # FastAPI application
│   ├── config.py         # Configuration
│   ├── database.py       # Database setup
│   ├── models.py         # SQLAlchemy models
│   ├── schemas.py        # Pydantic schemas
│   ├── auth.py           # Authentication
│   └── ai_service.py     # AI integrations
├── static/
│   ├── css/
│   │   └── style.css     # Design system
│   └── js/
│       └── api.js        # API client
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── login.html        # Login page
│   ├── register.html     # Registration
│   ├── brand_generator.html
│   ├── logo_studio.html
│   ├── content_ai.html
│   ├── sentiment.html
│   ├── chat.html
│   └── saved.html
├── start.py              # Startup script
├── requirements.txt      # Dependencies
├── .env.example          # Environment template
└── README.md             # This file
```

---

## 🔑 Environment Variables

Create a `.env` file with the following:

```env
# Application Settings
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Database
DATABASE_URL=sqlite:///./bizforge.db

# AI API Keys
GROQ_API_KEY=your-groq-api-key-here
HUGGINGFACE_TOKEN=your-huggingface-token-here

# Server Settings
HOST=0.0.0.0
PORT=8000
DEBUG=True
```

### Getting API Keys

1. **Groq API Key**:
   - Visit https://console.groq.com
   - Sign up for free
   - Create an API key
   - Copy to `.env`

2. **Hugging Face Token**:
   - Visit https://huggingface.co/settings/tokens
   - Sign up for free
   - Create a new token
   - Copy to `.env`

---

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get token
- `GET /api/auth/me` - Get current user

### AI Generation
- `POST /api/generate/brand` - Generate brand names
- `POST /api/generate/logo` - Generate logo concepts
- `POST /api/generate/content` - Generate marketing content
- `POST /api/analyze/sentiment` - Analyze sentiment
- `POST /api/chat` - AI chat assistant

### Saved Items
- `POST /api/saved` - Save an item
- `GET /api/saved` - Get all saved items
- `DELETE /api/saved/{id}` - Delete saved item

### Projects
- `POST /api/projects` - Create project
- `GET /api/projects` - Get all projects
- `GET /api/projects/{id}` - Get specific project
- `PUT /api/projects/{id}` - Update project
- `DELETE /api/projects/{id}` - Delete project

**Full API documentation**: See [API.md](API.md) or visit http://localhost:8000/docs

---

## 🚢 Deployment

### Heroku

```bash
# Install Heroku CLI
# Create Procfile
echo "web: uvicorn backend.main:app --host 0.0.0.0 --port \$PORT" > Procfile

# Deploy
heroku create your-app-name
heroku config:set GROQ_API_KEY=your-key
heroku config:set HUGGINGFACE_TOKEN=your-token
heroku config:set SECRET_KEY=your-secret
git push heroku main
```

### Docker

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### AWS / DigitalOcean / Render

See [SETUP.md](SETUP.md) for detailed deployment guides.

---

## 🧪 Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=backend

# Test specific endpoint
pytest tests/test_auth.py
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- **Groq** for blazing-fast LLaMA inference
- **Hugging Face** for open-source AI models
- **FastAPI** for the amazing web framework
- All contributors and users of BizForge

---

## 📞 Support

- **Documentation**: [Full Docs](SETUP.md)
- **API Reference**: [API.md](API.md)
- **Issues**: [GitHub Issues](https://github.com/yourusername/bizforge/issues)

---

<div align="center">

**Built with ⚡ by the BizForge Team**

[Website](https://bizforge.ai) • [Documentation](SETUP.md) • [API](API.md)

</div>
