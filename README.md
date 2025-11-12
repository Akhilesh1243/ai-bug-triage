# 🧠 AI Bug Triage Dashboard

An intelligent web application that automates **bug triage** — predicting issue priority and category using a lightweight **Machine Learning model**, and detecting **duplicate reports** in real time.

Built with:
- ⚡ **FastAPI (Python)** for backend APIs and ML inference  
- ⚛️ **React + Vite** for frontend visualization  
- 🤖 **Scikit-learn** for text classification and vectorization  

---

## 🚀 Features

✅ Predicts **bug priority** (`low`, `medium`, `high`)  
✅ Classifies bug **category** (`frontend`, `backend`, `database`, etc.)  
✅ Detects **duplicate issues** using TF-IDF + cosine similarity  
✅ Interactive **web dashboard** for users to test the AI model  
✅ Fast and modern **API layer** built with FastAPI  
✅ Modular, extensible code structure for future ML upgrades  


---

## 🧩 Tech Stack

| Layer | Technology |
|-------|-------------|
| **Frontend** | React, Vite, Tailwind CSS |
| **Backend** | FastAPI, Uvicorn |
| **Machine Learning** | Scikit-learn (TF-IDF + Logistic Regression) |
| **Database** | SQLAlchemy (PostgreSQL or SQLite) |
| **Serialization** | Pydantic |

---

## ⚙️ Installation

### 1️⃣ Backend Setup
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

---
```

### 2️⃣ Frontend Setup
```bash
cd client
npm install
npm run dev

```
### 🧠 Machine Learning Logic

- The model is trained on small sample bug reports.  
- Uses **TF-IDF Vectorizer** to encode text into numerical features.  
- Two separate **Logistic Regression** classifiers:
  - One for **priority**
  - One for **category**
- Duplicate detection is powered by **cosine similarity** on vectorized text pairs.

### Example prediction:
```json
{
  "predicted_priority": "high",
  "predicted_category": "backend"
}


