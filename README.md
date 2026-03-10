# 🎯 Pulse Ads — Multi-Agent AI Advertising System

> **AI agents that generate contextual, trend-driven advertisements in real-time.**

Pulse Ads is a multi-agent AI system that creates scroll-stopping digital advertisements by combining real-world signals (weather, news, trends, celebrity data) with product images. Upload a product photo, select a category, and 5 AI agents collaborate to produce a complete ad — creative concept, copy, and composite image — all contextually relevant to what's happening right now.

![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python)
![Next.js](https://img.shields.io/badge/Next.js-16-black?logo=next.js)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi)
![Ollama](https://img.shields.io/badge/Ollama-Llama_3.1_8B-purple)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Table of Contents

- [How It Works](#-how-it-works)
- [Architecture](#-architecture)
- [Agent Pipeline](#-agent-pipeline)
- [Tech Stack](#-tech-stack)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
  - [1. Clone the Repository](#1-clone-the-repository)
  - [2. Backend Setup](#2-backend-setup-python)
  - [3. Frontend Setup](#3-frontend-setup-nextjs)
  - [4. Install Ollama + LLM Model](#4-install-ollama--llm-model)
  - [5. Get API Keys](#5-get-api-keys)
  - [6. Configure Environment](#6-configure-environment)
- [Running the Project](#-running-the-project)
- [API Endpoints](#-api-endpoints)
- [Testing](#-testing)
- [Project Structure](#-project-structure)
- [Image Generation Options](#-image-generation-options)
- [Master Prompt for AI Setup](#-master-prompt-for-ai-setup)
- [Troubleshooting](#-troubleshooting)

---

## 🧠 How It Works

1. **User uploads** a product image and selects a category (food & beverage, fashion, electronics, etc.)
2. **Pulse Agent** scans real-world signals — current weather, trending topics, breaking news, celebrity activity
3. **Orchestrator Agent** analyzes all signals via LLM and picks the most compelling trend for the product
4. **Creative Director Agent** builds a complete creative concept — theme, scene, visual style, layout, mood, brand guidelines
5. **Copywriter Agent** writes headline, subheadline, body copy, CTA, hashtags, and platform-optimized captions
6. **Designer Agent** generates the final ad image — AI background + product composite + text overlays

All agents use **Llama 3.1 8B** running locally via Ollama. The system is designed for **Tamil Nadu / India** context with regional relevance baked into every agent.

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        FRONTEND (Next.js)                       │
│  Landing Page │ Dashboard │ Generator │ Campaigns │ Analytics   │
│                     Port 3000                                   │
└──────────────────────────┬──────────────────────────────────────┘
                           │ HTTP / REST
┌──────────────────────────▼──────────────────────────────────────┐
│                     BACKEND (FastAPI)                            │
│                       Port 8000                                 │
│  ┌──────────┐  ┌──────────────┐  ┌────────────────┐            │
│  │  Pulse   │→ │ Orchestrator │→ │   Creative     │            │
│  │  Agent   │  │    Agent     │  │   Director     │            │
│  └──────────┘  └──────────────┘  └───────┬────────┘            │
│       │                                  │                      │
│  ┌────▼─────┐                    ┌───────▼────────┐            │
│  │ Services │                    │   Copywriter   │            │
│  │•Weather  │                    │     Agent      │            │
│  │•Trends   │                    └───────┬────────┘            │
│  │•News     │                    ┌───────▼────────┐            │
│  │•Celebrity│                    │   Designer     │            │
│  └──────────┘                    │     Agent      │            │
│                                  └────────────────┘            │
└──────────────────────────┬──────────────────────────────────────┘
                           │
               ┌───────────▼───────────┐
               │   Ollama (LLM)        │
               │   Llama 3.1 8B        │
               │   Port 11434          │
               └───────────────────────┘
```

---

## 🤖 Agent Pipeline

| # | Agent | Input | Output | LLM? |
|---|-------|-------|--------|------|
| 1 | **Pulse Agent** | Location, category | Weather, trends, news, celebrity data | No (APIs) |
| 2 | **Orchestrator Agent** | Pulse signals, category | Best trend + reason + mood + ad angle | Yes |
| 3 | **Creative Director Agent** | Orchestrator output, category, platform | Theme, scene, visual style, layout, colors, audience | Yes |
| 4 | **Copywriter Agent** | Creative concept, orchestrator output | Headline, subheadline, CTA, caption, hashtags, variants | Yes |
| 5 | **Designer Agent** | Creative concept, copy, product image | Final composite ad image (PNG) | Yes (prompt engineering) |

### Signal Sources (Pulse Agent)

| Source | API | Cost | Region |
|--------|-----|------|--------|
| Weather | Open-Meteo | Free | Anywhere |
| Trends | Google Trends RSS | Free | Tamil Nadu, India |
| News | NewsData.io | Free tier (200 req/day) | Tamil Nadu, India |
| Celebrity | IMDB via RapidAPI | Free tier | India (Tamil + Bollywood) |

---

## ⚙ Tech Stack

### Backend
| Component | Technology |
|-----------|-----------|
| Framework | FastAPI 0.115 |
| Language | Python 3.12+ |
| LLM | Llama 3.1 8B via Ollama |
| Image Processing | Pillow (PIL) |
| HTTP Client | httpx |
| Image Gen (optional) | ComfyUI + Flux Schnell |

### Frontend
| Component | Technology |
|-----------|-----------|
| Framework | Next.js 16 |
| Language | TypeScript 5.9 |
| UI | React 19, Tailwind CSS 4.2 |
| Icons | Lucide React |

---

## 📋 Prerequisites

Before you begin, make sure you have the following installed:

| Software | Version | Download |
|----------|---------|----------|
| **Python** | 3.12 or higher | [python.org/downloads](https://www.python.org/downloads/) |
| **Node.js** | 18 or higher | [nodejs.org](https://nodejs.org/) |
| **Git** | Latest | [git-scm.com](https://git-scm.com/) |
| **Ollama** | Latest | [ollama.com/download](https://ollama.com/download) |

### Verify Prerequisites

Open a terminal and run:

```bash
python --version    # Should show 3.12+
node --version      # Should show 18+
git --version       # Should show 2.x+
ollama --version    # Should show 0.x+
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Dineshk4rthick/multiagen_ad.git
cd multiagen_ad
```

### 2. Backend Setup (Python)

```bash
# Navigate to backend
cd backend

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Windows (CMD):
.\venv\Scripts\activate.bat
# macOS / Linux:
source venv/bin/activate

# Install all Python dependencies
pip install -r requirements.txt
```

**What gets installed:**

| Package | Purpose |
|---------|---------|
| `fastapi` | Web framework for the API |
| `uvicorn` | ASGI server to run FastAPI |
| `httpx` | Async HTTP client for API calls |
| `python-dotenv` | Load environment variables from .env |
| `pydantic` | Data validation |
| `Pillow` | Image processing & compositing |
| `python-multipart` | File upload handling |
| `pytrends` | Google Trends (legacy, optional) |

### 3. Frontend Setup (Next.js)

```bash
# From the project root, navigate to frontend
cd pulse-ads

# Install Node.js dependencies
npm install
```

### 4. Install Ollama + LLM Model

1. **Download Ollama** from [ollama.com/download](https://ollama.com/download) and install it.

2. **Pull the Llama 3.1 8B model** (this is the brain of all AI agents):

```bash
ollama pull llama3.1:8b
```

> ⚠️ **This downloads approximately 4.9 GB.** Make sure you have enough disk space and a stable internet connection.

3. **Verify Ollama is running:**

```bash
ollama list
# Should show: llama3.1:8b
```

Ollama runs automatically in the background on port 11434. If it's not running:

```bash
ollama serve
```

### 5. Get API Keys

You need API keys for two services. Both have free tiers:

#### NewsData.io (Required — for news signals)

1. Go to [newsdata.io](https://newsdata.io/)
2. Sign up for a free account
3. Go to Dashboard → API Keys
4. Copy your API key

#### RapidAPI — IMDB (Optional — for celebrity trends)

1. Go to [rapidapi.com](https://rapidapi.com/)
2. Sign up for a free account
3. Search for "IMDB" in the marketplace
4. Subscribe to a free tier
5. Copy your API key from the app's dashboard

### 6. Configure Environment

```bash
# In the backend/ directory
cp .env.example .env
```

Edit `.env` with your actual API keys:

```env
# NewsData.io API (REQUIRED)
NEWSDATA_API_KEY=your_actual_newsdata_key_here

# IMDB via RapidAPI (OPTIONAL — celebrity trends degrade gracefully)
RAPIDAPI_KEY=your_actual_rapidapi_key_here

# Default location (change if you're not in Chennai)
DEFAULT_LATITUDE=13.0827
DEFAULT_LONGITUDE=80.2707
DEFAULT_CITY=Chennai

# ComfyUI for AI image generation (OPTIONAL)
COMFYUI_URL=http://127.0.0.1:8188
```

---

## ▶ Running the Project

You need **3 terminals** running simultaneously:

### Terminal 1 — Ollama (LLM Server)

```bash
ollama serve
```

> Ollama usually starts automatically on install. If port 11434 is already in use, it's already running — skip this.

### Terminal 2 — Backend (FastAPI)

```bash
cd backend
.\venv\Scripts\Activate.ps1    # Windows PowerShell
# OR: source venv/bin/activate  # macOS/Linux

python -m uvicorn main:app --reload --port 8000
```

You should see:

```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Started reloader process
```

### Terminal 3 — Frontend (Next.js)

```bash
cd pulse-ads
npm run dev
```

You should see:

```
▲ Next.js 16.1.6
- Local: http://localhost:3000
```

### Open in Browser

- **Frontend:** [http://localhost:3000](http://localhost:3000)
- **Backend API docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Health check:** [http://localhost:8000/](http://localhost:8000/)

---

## 📡 API Endpoints

### Quick Test (Browser / curl)

```bash
# Health check
curl http://localhost:8000/

# Fetch real-world signals for Chennai
curl "http://localhost:8000/api/pulse?city=Chennai&category=food_beverage"

# Get trend analysis
curl "http://localhost:8000/api/orchestrate?city=Chennai&category=food_beverage&campaign_goal=increase+summer+sales"

# Get creative concept
curl "http://localhost:8000/api/creative?city=Chennai&category=food_beverage&platform=instagram"

# Get ad copy
curl "http://localhost:8000/api/copy?city=Chennai&category=food_beverage&platform=instagram"
```

### Full Pipeline (with product image upload)

```bash
# Generate a complete ad (requires product image file)
curl -X POST "http://localhost:8000/api/generate" \
  -F "product_image=@your_product.png" \
  -F "category=food_beverage" \
  -F "city=Chennai" \
  -F "platform=instagram" \
  -F "campaign_goal=boost summer sales"
```

### Endpoint Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `GET` | `/api/pulse` | Fetch real-world signals (weather, trends, news) |
| `GET` | `/api/orchestrate` | Pulse + trend analysis via LLM |
| `GET` | `/api/creative` | Pulse + Orchestrator + creative concept |
| `GET` | `/api/copy` | Pulse + Orchestrator + Creative + copywriting |
| `POST` | `/api/generate` | **Full pipeline** — all 5 agents + image output |

### Product Categories

| Category Value | Description |
|---------------|-------------|
| `food_beverage` | Drinks, snacks, meals, restaurants |
| `fashion_apparel` | Clothing, shoes, accessories |
| `electronics_accessories` | Phones, earbuds, laptops, gadgets |

### Platform Values

| Platform | Optimization |
|----------|-------------|
| `instagram` | Square 1:1, emoji captions, casual tone |
| `linkedin` | Professional tone, no emojis |
| `facebook` | Conversational, community-oriented |
| `youtube` | Hook-first, description-style body |

---

## 🧪 Testing

### Test Individual Agents

```bash
cd backend
.\venv\Scripts\Activate.ps1    # Activate venv

# Test Pulse Agent (no LLM needed)
python -c "import asyncio; from agents.pulse_agent import run_pulse_agent; print(asyncio.run(run_pulse_agent(13.0827, 80.2707, 'Chennai', 'food_beverage')))"

# Test Orchestrator (needs Ollama running)
python -c "
import asyncio, json
from agents.pulse_agent import run_pulse_agent
from agents.orchestrator_agent import run_orchestrator_agent

async def test():
    pulse = await run_pulse_agent(13.0827, 80.2707, 'Chennai', 'food_beverage')
    result = await run_orchestrator_agent(pulse, 'food_beverage', 'summer sales')
    print(json.dumps(result, indent=2))

asyncio.run(test())
"
```

### Test Full Pipeline via API

```bash
# Start the server first, then in another terminal:
curl "http://localhost:8000/api/copy?city=Chennai&category=food_beverage&platform=instagram&campaign_goal=increase+summer+sales"
```

---

## 📁 Project Structure

```
multiagen_ad/
│
├── backend/                        # Python FastAPI backend
│   ├── main.py                     # FastAPI app, all API endpoints
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example                # Template for environment variables
│   ├── .gitignore                  # Git ignore rules
│   │
│   ├── agents/                     # AI Agent modules
│   │   ├── pulse_agent.py          # Signal gathering (weather, trends, news)
│   │   ├── orchestrator_agent.py   # Trend analysis & selection via LLM
│   │   ├── creative_director_agent.py  # Creative concept generation
│   │   ├── copywriter_agent.py     # Ad copy & caption generation
│   │   └── designer_agent.py       # Image generation & compositing
│   │
│   ├── services/                   # External service integrations
│   │   ├── llm.py                  # Ollama LLM client (Llama 3.1 8B)
│   │   ├── weather.py              # Open-Meteo weather API
│   │   ├── trends.py               # Google Trends RSS feed
│   │   ├── news.py                 # NewsData.io news API
│   │   ├── celebrity.py            # IMDB RapidAPI celebrity trends
│   │   ├── twitter.py              # Twitter/X API (disabled — too expensive)
│   │   ├── comfyui.py              # ComfyUI image generation client
│   │   └── image_compositor.py     # PIL image compositing (text, product overlay)
│   │
│   └── outputs/                    # Generated ad images (git-ignored)
│
├── pulse-ads/                      # Next.js frontend
│   ├── app/
│   │   ├── page.tsx                # Landing page
│   │   ├── layout.tsx              # Root layout
│   │   ├── globals.css             # Global styles (Tailwind)
│   │   ├── login/page.tsx          # Login page
│   │   └── dashboard/
│   │       ├── page.tsx            # Dashboard overview
│   │       ├── layout.tsx          # Dashboard layout (sidebar + header)
│   │       ├── generator/page.tsx  # Ad generator page
│   │       ├── campaigns/page.tsx  # Campaigns management
│   │       ├── analytics/page.tsx  # Analytics dashboard
│   │       └── assets/page.tsx     # Asset library
│   │
│   ├── components/
│   │   ├── landing/                # Landing page components
│   │   │   ├── Navbar.tsx
│   │   │   ├── Hero.tsx
│   │   │   ├── Features.tsx
│   │   │   ├── CTA.tsx
│   │   │   └── Footer.tsx
│   │   └── dashboard/              # Dashboard components
│   │       ├── Sidebar.tsx
│   │       ├── DashboardHeader.tsx
│   │       └── generator/
│   │           ├── AdPreview.tsx
│   │           ├── AIAgentsActivity.tsx
│   │           ├── ProductAssets.tsx
│   │           └── PulseSignals.tsx
│   │
│   ├── package.json
│   ├── tsconfig.json
│   ├── next.config.ts
│   └── postcss.config.mjs
│
└── README.md                       # This file
```

---

## 🖼 Image Generation Options

The Designer Agent currently supports **ComfyUI with Flux Schnell** for AI background generation. If ComfyUI is not available, it falls back to a gradient placeholder background and still composites the product + text overlays.

### Current Setup (Placeholder Mode)
- Works out of the box — no GPU required
- Generates gradient background from creative concept colors
- Product image composited with proper placement & scale
- Text overlays (headline, subheadline, CTA button) with shadow rendering

### With ComfyUI (Optional — requires GPU)
Set `COMFYUI_URL` in `.env` to point to a machine running ComfyUI with Flux Schnell:
1. Install [ComfyUI](https://github.com/comfyanonymous/ComfyUI)
2. Download [Flux Schnell fp16](https://huggingface.co/black-forest-labs/FLUX.1-schnell) model
3. Install [BiRefNet](https://github.com/ZhengPeng7/BiRefNet) custom node for product cutout
4. Update `.env`: `COMFYUI_URL=http://<gpu-machine-ip>:8188`

### Cloud API Alternatives (for low VRAM GPUs)
If you have a low-VRAM GPU (e.g., RTX 3050), consider these cloud APIs instead of ComfyUI:

| Provider | Free Tier | Best For |
|----------|-----------|----------|
| Together AI | $5 free credits (~1600 images) | Best value |
| Black Forest Labs | 10 free images/day | Official Flux |
| Fal.ai | $10 free credits | Easy API |
| Replicate | Free trial | Well documented |
| Hugging Face | Free (rate-limited) | Zero cost |

---

## 🤖 Master Prompt for AI Setup

> **Copy-paste this prompt to any AI assistant (ChatGPT, Claude, Copilot, etc.) to get help setting up the project on your machine:**

```
I need help setting up the Pulse Ads project — a multi-agent AI advertising system. Here's what I need:

PROJECT: https://github.com/Dineshk4rthick/multiagen_ad.git
OS: [Windows/macOS/Linux] (specify yours)

SETUP STEPS TO HELP ME WITH:

1. CLONE & NAVIGATE:
   - Clone the repo and cd into it

2. BACKEND (Python):
   - Create a Python 3.12+ virtual environment in the backend/ folder
   - Activate it
   - Install requirements: pip install -r requirements.txt
   - Copy .env.example to .env
   - I need to add my API keys for:
     a) NewsData.io (free at newsdata.io — sign up and get API key)
     b) RapidAPI IMDB (optional — free at rapidapi.com, search "IMDB")

3. OLLAMA (Local LLM):
   - Help me install Ollama from ollama.com/download
   - Pull the model: ollama pull llama3.1:8b (4.9 GB download)
   - Verify it's running on port 11434

4. FRONTEND (Next.js):
   - cd into pulse-ads/ folder
   - Run npm install
   - Verify it starts with npm run dev on port 3000

5. RUN EVERYTHING:
   - Terminal 1: ollama serve (if not already running)
   - Terminal 2: cd backend && activate venv && python -m uvicorn main:app --reload --port 8000
   - Terminal 3: cd pulse-ads && npm run dev

6. VERIFY:
   - Backend health: curl http://localhost:8000/
   - Test signals: curl "http://localhost:8000/api/pulse?city=Chennai&category=food_beverage"
   - Test full pipeline: curl "http://localhost:8000/api/copy?city=Chennai&category=food_beverage&platform=instagram"

POTENTIAL ISSUES TO WATCH FOR:
- Python version must be 3.12+ (uses X | Y union syntax)
- Ollama must be running before starting the backend
- If NewsData.io key is missing, news signals will be empty (system still works)
- If RapidAPI key is missing, celebrity data will be empty (system still works)
- The frontend is currently static UI — backend API integration is in progress

Give me exact commands for my OS, step by step.
```

---

## 🔧 Troubleshooting

### "Ollama is not running" / Connection refused on port 11434

```bash
# Start Ollama manually
ollama serve

# Verify the model is installed
ollama list
# Should show: llama3.1:8b

# If not installed, pull it
ollama pull llama3.1:8b
```

### "Module not found" errors in Python

```bash
cd backend
# Make sure venv is activated
.\venv\Scripts\Activate.ps1   # Windows
source venv/bin/activate       # macOS/Linux

# Reinstall requirements
pip install -r requirements.txt
```

### "NEWSDATA_API_KEY not set" / Empty news results

1. Sign up at [newsdata.io](https://newsdata.io/) (free)
2. Copy your API key
3. Add it to `backend/.env`:
   ```
   NEWSDATA_API_KEY=your_key_here
   ```

### Backend starts but endpoints return 500 errors

- Check that **Ollama is running** and the model is pulled
- Check the terminal running the backend for detailed error logs
- Test without LLM first: `curl http://localhost:8000/api/pulse?city=Chennai`

### Frontend shows blank page

```bash
cd pulse-ads
npm install    # Reinstall dependencies
npm run dev    # Restart dev server
```

### Port already in use

```bash
# Find and kill the process using the port
# Windows:
netstat -ano | findstr :8000
taskkill /PID <pid> /F

# macOS/Linux:
lsof -i :8000
kill -9 <pid>
```

---

## 📜 License

MIT License — feel free to use, modify, and distribute.

---

## 👤 Author

**Dinesh Karthick** — [@Dineshk4rthick](https://github.com/Dineshk4rthick)

---

> Built with 🧠 AI agents and ☕ chai in Chennai, Tamil Nadu. 
