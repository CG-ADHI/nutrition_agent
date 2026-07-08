# Nutrition Agent — AI-Powered Personalised Nutrition Guidance

> Built on **IBM Watsonx AI** (Granite LLM + Slate Embeddings) · LangChain · FastAPI · ChromaDB

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                      FastAPI REST API (:8000)                       │
│   /query  /meal-plan  /nutrition-info  /health-advice  /log-meal    │
└────────────────────────┬────────────────────────────────────────────┘
                         │
              ┌──────────▼──────────┐
              │  NutritionOrchestrator │  ← IBM Watsonx Intent Classifier
              └──────────┬──────────┘
         ┌───────────────┼──────────────────┐────────────┐
         ▼               ▼                  ▼            ▼
  ┌─────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
  │ Nutrition   │ │  Diet        │ │  Health      │ │  Food Log    │
  │ Knowledge   │ │  Recommend.  │ │  Advisory    │ │  & Feedback  │
  │ Agent       │ │  Agent       │ │  Agent       │ │  Agent       │
  └──────┬──────┘ └──────┬───────┘ └──────┬───────┘ └──────┬───────┘
         │               │                │                  │
         ▼               ▼                ▼                  ▼
  ┌─────────────────────────────────────────────────────────────────┐
  │  IBM Watsonx Granite-13B-Chat-v2  +  Slate Embeddings           │
  ├─────────────────────────────────────────────────────────────────┤
  │  ChromaDB Vector Store (RAG)  +  USDA FoodData Central API      │
  └─────────────────────────────────────────────────────────────────┘
```

---

## Features

| Feature | Description |
|---------|-------------|
| 🥗 **Personalised Meal Plans** | Daily meal plans based on age, BMI, TDEE, conditions, allergies, cultural prefs |
| 🔍 **Nutritional RAG Retrieval** | Retrieves macros/micros from ChromaDB knowledge base + USDA FoodData Central |
| 📊 **Diet Tracking & Feedback** | Log meals via text, get instant nutritional gap analysis |
| 🏥 **Preventive Health Focus** | Diabetes, hypertension, heart disease, kidney disease diet guidance |
| 🤖 **Multi-Agent System** | 4 specialised agents orchestrated by IBM Watsonx intent classifier |
| 📈 **Visualisation Dashboard** | HTML dashboard showing daily nutrient intake, deficiencies, progress |

---

## Project Structure

```
nutrition_agent/
├── main.py                         # Application entry point
├── requirements.txt
├── .env.example                    # Environment variable template
│
├── agents/
│   ├── nutrition_knowledge_agent.py   # Agent 1: RAG + USDA food lookup
│   ├── diet_recommendation_agent.py   # Agent 2: Personalised meal plans
│   ├── health_advisory_agent.py       # Agent 3: Preventive health guidance
│   ├── food_log_feedback_agent.py     # Agent 4: Meal tracking + analysis
│   └── orchestrator.py               # Multi-agent router (IBM Watsonx classifier)
│
├── api/
│   └── main.py                        # FastAPI REST API (all endpoints)
│
├── rag/
│   ├── vector_store.py                # ChromaDB + IBM Watsonx Embeddings
│   └── usda_client.py                 # USDA FoodData Central API client
│
├── utils/
│   ├── config.py                      # Settings (env vars, Pydantic)
│   ├── models.py                      # All Pydantic data models
│   ├── watsonx_client.py              # IBM Watsonx LLM + Embeddings factory
│   └── logger.py                      # Structured logging (structlog)
│
├── dashboard/
│   └── index.html                     # Visualisation dashboard
│
├── data/
│   ├── nutrition_docs/                # Drop PDF/TXT nutrition documents here
│   └── chroma_db/                     # Persisted vector store (auto-created)
│
└── tests/
    ├── test_agents.py                 # Unit tests (no IBM API needed)
    └── test_api.py                    # Integration tests (mocked IBM API)
```

---

## Quick Start

### 1. Prerequisites

```bash
Python >= 3.10
```

### 2. Install dependencies

```bash
cd nutrition_agent
pip install -r requirements.txt
```

### 3. Configure environment

```bash
cp .env.example .env
# Edit .env with your IBM Watsonx credentials:
#   WATSONX_API_KEY=...
#   WATSONX_PROJECT_ID=...
#   WATSONX_URL=https://us-south.ml.cloud.ibm.com
```

### 4. (Optional) Add your own nutrition documents

Drop `.pdf` or `.txt` files into `data/nutrition_docs/`. The system ships with
built-in seed knowledge covering macros, micronutrients, and disease-specific
diets. Custom documents are ingested automatically at startup.

### 5. Run the API

```bash
python main.py
# API available at http://localhost:8000
# Swagger UI at  http://localhost:8000/docs
```

---

## API Endpoints

| Method | Path | Agent | Description |
|--------|------|-------|-------------|
| `GET` | `/api/v1/health` | — | Health check |
| `POST` | `/api/v1/query` | **Orchestrator** | Universal endpoint — auto-routes |
| `POST` | `/api/v1/meal-plan` | Diet Recommendation | Personalised daily meal plan |
| `POST` | `/api/v1/nutrition-info` | Nutrition Knowledge | Food/nutrient facts |
| `POST` | `/api/v1/health-advice` | Health Advisory | Chronic disease nutrition |
| `POST` | `/api/v1/log-meal` | Food Log & Feedback | Log meals + get analysis |
| `GET` | `/api/v1/food-search?q=` | Utility | Search USDA FoodData |
| `GET` | `/api/v1/food-nutrients/{id}` | Utility | Nutrient data by FDC ID |
| `POST` | `/api/v1/ingest-docs` | System | Ingest documents into RAG |

---

## Example Requests

### Get a Personalised Meal Plan

```bash
curl -X POST http://localhost:8000/api/v1/meal-plan \
  -H "Content-Type: application/json" \
  -d '{
    "user_profile": {
      "user_id": "u001",
      "name": "Alice",
      "age": 32,
      "weight_kg": 68,
      "height_cm": 165,
      "gender": "female",
      "activity_level": "moderate",
      "fitness_goal": "weight_loss",
      "health_conditions": [],
      "dietary_preferences": ["vegetarian"],
      "allergies": ["gluten"],
      "cultural_preferences": "Indian"
    },
    "query": "Create a balanced vegetarian meal plan for weight loss"
  }'
```

### Log a Meal & Get Feedback

```bash
curl -X POST http://localhost:8000/api/v1/log-meal \
  -H "Content-Type: application/json" \
  -d '{
    "user_profile": { ... },
    "query": "I ate oatmeal with banana for breakfast, dal rice for lunch, and salad for dinner"
  }'
```

### Get Diabetes Nutrition Advice

```bash
curl -X POST http://localhost:8000/api/v1/health-advice \
  -H "Content-Type: application/json" \
  -d '{
    "user_profile": {
      "user_id": "u002",
      "age": 55,
      "weight_kg": 85,
      "height_cm": 172,
      "gender": "male",
      "activity_level": "light",
      "fitness_goal": "general_health",
      "health_conditions": ["diabetes", "hypertension"],
      "dietary_preferences": [],
      "allergies": []
    },
    "query": "What dietary changes should I make to manage my Type 2 diabetes?"
  }'
```

---

## Running Tests

```bash
cd nutrition_agent
# Unit tests (no IBM credentials required)
pytest tests/test_agents.py -v

# API integration tests (mocked IBM)
pytest tests/test_api.py -v

# All tests
pytest tests/ -v --tb=short
```

---

## IBM Watsonx Models Used

| Role | Model ID |
|------|----------|
| LLM (text generation) | `ibm/granite-13b-chat-v2` |
| Embeddings (RAG) | `ibm/slate-125m-english-rtrvr` |

Alternative models available in IBM Watsonx:
- `ibm/granite-20b-multilingual` — for multilingual users
- `meta-llama/llama-3-70b-instruct` — for higher capability

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| LLM & Embeddings | IBM Watsonx AI (Granite + Slate) |
| Orchestration | LangChain + custom multi-agent router |
| RAG Vector Store | ChromaDB |
| Nutritional Data | USDA FoodData Central API |
| API Framework | FastAPI |
| Data Validation | Pydantic v2 |
| Logging | structlog |
| Testing | pytest |

---

## Disclaimer

This system provides AI-generated nutritional guidance for informational purposes only.
It is **not** a substitute for professional medical or dietetic advice.
Always consult a registered dietitian or physician for personalised medical nutrition therapy.
