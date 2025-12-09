# Dynamic Pricing Engine (Pathway Hackathon)

## Overview
Real-time dynamic pricing engine that ingests demand signals and competitor prices, computes streaming features, scores candidate prices with an online model, and performs RAG policy checks using Pathway's Document Store + LLM xPack.

## Files
- `pathway_pipeline.py` — main Pathway pipeline (ingest → feature engineering → candidate pricing → policy check → publish)
- `policy_checker.py` — RAG-based policy checker using xPack (prompt templates + retrieval)
- `online_model.py` — lightweight online model (river-based) wrapper
- `simulate_data.py` — data simulator to produce `orders`, `views`, `competitors` streams
- `api/main.py` — FastAPI service to consume recommendations and expose admin endpoints
- `docker-compose.yml` — skeleton to run Pathway, Kafka (or simulated), API, Postgres

## Quick start (development)
1. Create virtualenv and install dependencies:

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Fill `.env` using `.env.example`.
3. Start local infra (Kafka/Pathway) or run demos:

```bash
# Option A: Run simulate data + pipeline locally (no docker required)
python simulate_data.py &
python pathway_pipeline.py

# Option B: Use docker-compose to bring up Pathway + Kafka (edit docker-compose.yml first)
docker-compose up --build
```

4. Watch `price_recommendations` topic or start API:

```bash
uvicorn api.main:app --reload --port 8000
```

## Demo plan

* Start simulator (replaying CSVs) — streams to topics
* Start pipeline — computes recommendations and publishes to `price_recommendations`
* Open API dashboard to view live recommendations and policy evidence
* Edit a policy file in `docs/policies` and observe live blocking / RAG evidence
