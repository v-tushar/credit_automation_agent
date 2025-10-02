# Credit Automation Agents Project

## Overview
This project demonstrates a multi-agent system using LangGraph and FastAPI to automate credit data workflows.

## Components
- **data/synthetic_credit_data.csv**: Synthetic dataset with 10,000 records.
- **src/state.py**: Defines system state with Pydantic.
- **src/nodes.py**: Nodes for consent, ingestion, feature engineering, risk scoring, policy, and offer decisions.
- **src/graph.py**: LangGraph orchestration of nodes.
- **src/app.py**: FastAPI API exposing /decision endpoint.
- **policies/sample_policy.txt**: Mock SYW credit policy.

## Run Instructions
1. Install requirements: `pip install -r requirements.txt`
2. Run API: `uvicorn src.app:api --reload`
3. Send POST request:
```bash
curl -X POST "http://127.0.0.1:8000/decision?user_id=test_user"
```
