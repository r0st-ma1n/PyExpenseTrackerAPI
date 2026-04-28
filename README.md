# PyExpenseTrackerAPI

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green?logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue?logo=postgresql)
![Docker](https://img.shields.io/badge/Docker-enabled-blue?logo=docker)
![Status](https://img.shields.io/badge/status-MVP-success)

A personal finance API built with Python, FastAPI, PostgreSQL and Docker.

---

## Overview

This project provides:

- Income and expense tracking
- Financial analytics
- Budget monitoring
- Category reports
- Dashboard summaries
- PostgreSQL persistence

---

## Architecture

```text
Client
  |
FastAPI
  |
Routers
  |
Services Layer
  |
SQLAlchemy ORM
  |
PostgreSQL (Docker)
```

---

## Features

Track transactions:

```text
Salary +1500
Groceries -35
Coffee -5
```

Compute balance:

```text
1500 - 40 = 1460
```

Budget monitoring:

```text
Food budget: 100
Spent: 25
Remaining: 75
```

Analytics dashboard:

```text
Top category: food
```

---

## Tech Stack

| Layer | Technology |
|------|------------|
| Backend | Python |
| API | FastAPI |
| ORM | SQLAlchemy |
| Database | PostgreSQL |
| Containerization | Docker |
| Validation | Pydantic |

---

## API Examples

### Create Transaction

```http
POST /transactions
```

Request:

```json
{
 "title":"Salary",
 "amount":1500,
 "type":"income",
 "category":"work"
}
```

---

### Get Balance

```http
GET /balance
```

Response:

```json
{
 "income":1500,
 "expenses":40,
 "balance":1460
}
```

---

### Monthly Report

```http
GET /reports/monthly
```

Response:

```json
{
 "food":25,
 "transport":15
}
```

---

### Dashboard

```http
GET /dashboard
```

Response:

```json
{
 "income":1500,
 "expenses":40,
 "balance":1460,
 "transactions_count":3,
 "top_expense_category":"food"
}
```

---

### Budget Check

```http
GET /budget/food?limit=100
```

Response:

```json
{
 "category":"food",
 "budget":100,
 "spent":25,
 "remaining":75,
 "over_budget":false
}
```

---

## Run Locally

Clone:

```bash
git clone https://github.com/yourusername/PyExpenseTrackerAPI.git
cd PyExpenseTrackerAPI
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate:

Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start PostgreSQL:

```bash
docker compose up -d
```

Run API:

```bash
uvicorn app.main:app --reload
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

---

## Project Structure

```text
app/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── routers/
│   ├── transactions.py
│   ├── analytics.py
│   └── budgets.py
└── services/
    ├── transaction_service.py
    ├── analytics_service.py
    └── budget_service.py
```

---

## Example Workflow

Create income:

```text
POST /transactions
```

Create expenses:

```text
POST /transactions
```

Check:

```text
GET /balance
GET /dashboard
GET /reports/monthly
```

Monitor budget:

```text
GET /budget/food?limit=100
```

---

## Roadmap

Planned improvements:

- Update transactions
- Persistent budgets
- Date filters
- Recurring transactions
- Authentication
- CSV export
- Alembic migrations

---

## Author

Backend pet project built to practice:

- REST API design
- Financial domain logic
- Service layer architecture
- PostgreSQL
- Docker