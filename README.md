# BlackRock Backend Challenge

##Overview

This project implements a FastAPI-based backend system for automated retirement micro-savings.

The system:
- Parses transactions
- Applies validation rules
- Applies temporal rules (Q, P, K)
- Computes savings per period
- Compares dynamic investment strategies (NPS vs Index vs Risk Mix)
- Tracks API performance metrics
- Is fully Dockerized
- Includes unit testing

The application runs on **port 5477** as required.

---

## Features

### Transaction Parsing
- Converts date to Unix timestamp
- Rounds amount to nearest 100 (ceiling logic)
- Computes remanent (micro-saving)
- Calculates total transaction amount & ceiling

Endpoint:
POST /blackrock/challenge/v1/transactions:parse

---

### Transaction Validation
- Rejects negative amounts
- Rejects duplicate (timestamp, amount)
- Separates valid and invalid transactions

Endpoint:
POST /blackrock/challenge/v1/transactions:validator

---

### Temporal Rule Engine (Q, P, K)

Q Rule (Override):
- Overrides remanent in a date range

P Rule (Additive):
- Adds extra value to remanent in a date range

K Rule (Grouping):
- Groups savings into independent time periods

---

### Investment Strategy Engine

Dynamic rate-based comparison:

- PURE_NPS (100% NPS)
- PURE_INDEX (100% Index)
- RISK_ALLOCATED_MIX (Age-based allocation)
- BEST_STRATEGY (highest inflation-adjusted return)

Calculations include:
- Compound growth
- Inflation adjustment
- Tax benefit (NPS portion only)
- Age-based risk allocation

Endpoint:
POST /blackrock/challenge/v1/returns:compare

---

### Performance Monitoring

Tracks:
- API call count
- Average execution time
- Last execution time
- Memory usage
- Active threads
- Uptime

Endpoint:
GET /blackrock/challenge/v1/performance

---

## Project Structure

```
app/
 ├── routers/
 ├── services/
 ├── utils/
 └── main.py

test/
Dockerfile
requirements.txt
README.md
```

Architecture follows:
- Router layer
- Service layer
- Utility layer
- Clean separation of concerns

---

## Run with Docker

### Build Image

docker build -t blk-hacking-ind-sumaiya_rahman .

### Run Container

docker run -p 5477:5477 blk-hacking-ind-sumaiya_rahman

Application URL:
http://localhost:5477

Swagger:
http://localhost:5477/docs

---

## Run Locally

Install dependencies:

pip install -r requirements.txt

Run server:

uvicorn app.main:app --reload --port 5477

---

## Run Tests

pytest test/

Includes unit tests for:
- Performance metrics
- Validation
- Temporal rules
- Investment logic

---

## Example Request (returns:compare)

{
  "transactions": [
    {
      "date": "2023-10-12 20:15:30",
      "amount": 250
    }
  ],
  "age": 30,
  "wage": 50000,
  "rates": {
    "nps": 0.08,
    "index": 0.12,
    "inflation": 0.06
  }
}

---

## Engineering Highlights

- Dynamic financial rate modeling
- Age-based risk allocator
- Strategy comparison engine
- Temporal rule engine (Q, P, K)
- Production-style project structure
- Dockerized deployment
- API performance instrumentation
- Unit tested

---

## Deployment

- Public GitHub repository
- Docker image exposed on port 5477
- Ready for containerized deployment
