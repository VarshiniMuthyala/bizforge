# BizForge - 5-Minute Quick Start Guide

Get BizForge running in 5 minutes or less!

## Prerequisites Check

Before starting, make sure you have:
- [ ] Python 3.10+ installed (`python --version`)
- [ ] Internet connection
- [ ] Text editor

## Step 1: Setup (2 minutes)

```bash
# Navigate to project
cd bizforge

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Step 2: Get API Keys (2 minutes)

### Groq API Key (Required for AI features)
1. Go to https://console.groq.com
2. Sign up (free)
3. Click "Create API Key"
4. Copy the key

### Hugging Face Token (Optional, for sentiment analysis)
1. Go to https://huggingface.co/settings/tokens
2. Sign up (free)
3. Click "New token"
4. Copy the token

## Step 3: Configure (30 seconds)

```bash
# Copy environment template
cp .env.example .env

# Edit .env file and add your keys:
# GROQ_API_KEY=your-groq-key-here
# HUGGINGFACE_TOKEN=your-hf-token-here
```

## Step 4: Run (30 seconds)

```bash
python start.py
```

That's it! 🎉

## Access Your App

Open your browser and visit:
- **App**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## First Steps

1. Click "Create Free Account"
2. Register with email and password
3. Start generating brand names!

## Troubleshooting

### Port already in use?
```bash
# Change port in start.py or kill the process using port 8000
```

### Module not found?
```bash
# Make sure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt
```

### API key errors?
- Check that your `.env` file exists
- Verify API keys are correct
- Make sure no extra spaces in `.env`

## Next Steps

- Read the [full README](README.md)
- Check out [API documentation](API.md)
- See [deployment guide](SETUP.md)

---

**Need help?** Check the full documentation or open an issue!
