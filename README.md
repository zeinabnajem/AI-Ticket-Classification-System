# 🎫 AI Ticket Classification System

An end-to-end AI-powered ticket classification system built using Machine Learning, FastAPI, PostgreSQL, and Docker.

The system automatically classifies support tickets into categories such as:

- Technical Issues
- Billing
- Account Problems
- Shipping
- Complaints

---

# 🚀 Features

✅ NLP-based ticket classification using TF-IDF + Logistic Regression  

✅ REST API for real-time predictions using FastAPI  

✅ PostgreSQL database integration  

✅ Dockerized deployment using Docker  

✅ Modular backend architecture for scalability and maintainability  

✅ End-to-end ML workflow from training to deployment  

---

# 🏗 Project Structure

```text
project/

├── app/
│   ├── routes/
│   │     ml_routes.py
│   │     ticket_routes.py
│   │
│   ├── services/
│   │     ml_services.py
│   │     ticket_services.py
│   │
│   ├── schemas/
│   │     ml_schema.py
│   │     ticket_schema.py
│   │
│   ├── models/
│   │     ticket_model.py
│   │
│   ├── utils/
│   │     exceptions.py
│   │     logger.py
│   │
│   ├── database.py
│   └── dependencies.py
│
├── data/
│      ticket_classification_dataset.csv
│
├── saved_models/
│      ticket_model.pkl
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── main.py
```

---

# 🧠 Machine Learning Pipeline

```text
Dataset
   ↓
Preprocessing (TF-IDF)
   ↓
Logistic Regression Training
   ↓
Save Model (.pkl)
   ↓
Load Model
   ↓
FastAPI Prediction Endpoint
   ↓
Return Predicted Category
```

---

# 🛠 Tech Stack

- Python
- FastAPI
- Scikit-learn
- PostgreSQL
- SQLAlchemy
- Docker
- Docker Compose
- Pandas

---

# ⚡ API Example

## Predict Ticket Category

### Endpoint

```http
POST /ml/predict
```

### Request

```json
{
  "text":"payment failed"
}
```

### Response

```json
{
  "prediction":"billing"
}
```

---

# ▶ Running Without Docker

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run API

```bash
uvicorn main:app --reload
```

Open:

```text
http://localhost:8000/docs
```

---

# 🐳 Running With Docker

Build and run:

```bash
docker-compose up --build
```

Open:

```text
http://localhost:8000/docs
```

---

# 📌 Example Ticket Predictions

| Ticket Text | Prediction |
|------------|------------|
| Payment failed during checkout | Billing |
| My account is locked | Account Problem |
| Delivery still has not arrived | Shipping |
| App crashes when I open it | Technical Issue |
| Your service is terrible | Complaint |

---

