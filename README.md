# Lead Scoring Backend

A **FastAPI** backend that scores leads based on product offers and lead data using simple rule-based and mock AI logic.

It supports:

* JSON input for product offers
* CSV upload for leads
* Intent scoring (High / Medium / Low)
* Results in JSON or CSV format

---

## 🚀 Setup

### 1. Clone the Repository

```bash
git clone https://github.com/santhosh1188/lead-scoring-backend
cd lead-scoring-backend
```

### 2. Create Virtual Environment

```bash
python -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. (Optional) Run with Docker

```bash
docker build -t lead-scoring .
docker run -p 8000:8000 lead-scoring
```

---

## 🧠 API Usage

Access Swagger UI at:
👉 [http://localhost:8000/docs](http://localhost:8000/docs)

### 1. Create Offer

```bash
curl.exe -X POST 'http://localhost:8000/offer' -H 'Content-Type: application/json' -d '{ "name": "AI Outreach Automation", "value_props": ["24/7 outreach", "6x more meetings"], "ideal_use_cases": ["B2B SaaS mid-market"] }'
```

### 2. Upload Leads

```bash
curl.exe -X POST 'http://localhost:8000/leads/upload' -F 'file=@leads.csv'
```

**Example leads.csv**

```
name,role,company,industry,location,linkedin_bio
Ava Patel,Head of Growth,FlowMetrics,SaaS,USA,Experienced growth leader in SaaS
John Doe,Manager,TechCorp,Tech,USA,Marketing specialist
Jane Smith,Intern,ShopEasy,Retail,USA,Entry-level retail worker
```

### 3. Score Leads

```bash
curl.exe -X POST 'http://localhost:8000/score'
```

### 4. View Results

```bash
curl.exe 'http://localhost:8000/results' | jq
```

### 5. Export Results

```bash
curl.exe 'http://localhost:8000/results/export' > results.csv
```

---

## ⚙️ Scoring Logic

**Rule-based (Max 50 points):**

* Role: Head/VP → +20, Manager → +10, Others → +0
* Industry: Exact match → +20, Adjacent → +10
* Completeness: All fields present → +10

**Mock AI (Max 50 points):**

* High: Decision-makers in SaaS
* Medium: Influencers or Tech industries
* Low: Interns or irrelevant industries

---

## 🤖 AI Integration

**Current:** Uses mock AI (simulated GPT).
**Future:** Integrates OpenAI API (`OPENAI_API_KEY` required).

Prompt format:

```
Intent: [High/Medium/Low]
Reasoning: [Explanation]
```

---

## 🧪 Testing

Run unit tests:

```bash
pytest tests/test_scoring.py
```

Expected result:

```
2 tests passed
```

---

## 🌍 Deployment

**Local:**

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**Railway:**
- **Live API**: https://lead-scoring-backend-production-7c4f.up.railway.app
- **Swagger UI**: https://lead-scoring-backend-production-7c4f.up.railway.app/docs

### Setup
1. Clone: `git clone https://github.com/santhosh1188/lead-scoring-backend`
2. Install: `pip install -r requirements.txt`
3. Run: `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`

### API Usage (cURL)
```bash
curl -X POST "https://lead-scoring-backend-production-7c4f.up.railway.app/offer" -H "Content-Type: application/json" -d "{\"name\": \"AI Outreach Automation\", \"value_props\": [\"24/7 outreach\", \"6x more meetings\"], \"ideal_use_cases\": [\"B2B SaaS mid-market\"]}"
curl -X POST "https://lead-scoring-backend-production-7c4f.up.railway.app/leads/upload" -F "file=@leads.csv"
curl -X POST "https://lead-scoring-backend-production-7c4f.up.railway.app/score"
curl "https://lead-scoring-backend-production-7c4f.up.railway.app/results"
---

## 📤 Submission
### GitHub
-**Link**: https://github.com/santhosh1188/lead-scoring-backend