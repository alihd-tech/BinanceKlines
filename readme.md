<div align="center">

# Binance Futures klines collector

**Ingest Binance Futures testnet candles into MySQL — FastAPI shell, scheduled collectors, minimal HTTP surface.**

<br/>

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-111111?style=for-the-badge&logo=python&logoColor=white)](https://www.uvicorn.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)](https://www.sqlalchemy.org/)
[![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![Requests](https://img.shields.io/badge/Requests-FF4F00?style=for-the-badge&logo=python&logoColor=white)](https://requests.readthedocs.io/)
[![APScheduler](https://img.shields.io/badge/APScheduler-2962FF?style=for-the-badge&logo=python&logoColor=white)](https://apscheduler.readthedocs.io/)

<br/>

[![Code style](https://img.shields.io/badge/code-SQLAlchemy_ORM-555?style=flat-square)](https://www.sqlalchemy.org/)
[![API](https://img.shields.io/badge/API-Binance_Futures_Testnet-F0B90B?style=flat-square&logo=binance&logoColor=black)](https://testnet.binancefuture.com/)

</div>

---

## Contents

| | |
|:---|:---|
| **Learn** | [Overview](#overview) · [Project structure](#project-structure-and-functionality) · [Data flow](#how-data-flows) · [Config & HTTP](#configuration-constants-in-code) · [Run](#run-locally) |
| **Grow** | [Scale & extend](#how-to-scale-and-extend) |

---

## Overview

| Area | Detail |
|:--|:--|
| **API source** | `testnet.binancefuture.com` — futures klines, index price klines, mark price klines, premium index klines |
| **Persistence** | MySQL database `candles`, tables per series (see below) |
| **Scheduling** | `BackgroundScheduler` runs a subset of collectors on fixed intervals |
| **Framework** | FastAPI + Uvicorn (typical run), SQLAlchemy 2.x-compatible patterns |

---

## Project structure and functionality

### Repository layout

| Path | Role |
|:--|:--|
| [`main.py`](main.py) | FastAPI app: URL templates, `MODEL_MAPPING`, many `fetch_*_price_bulk` functions (per interval and price type), scheduler startup, `GET /` health endpoint |
| [`models.py`](models.py) | SQLAlchemy models: one table per combination of **price channel** (basic / index / mark / premium) and **candle interval** (e.g. `1m` … `1d`). Basic candles include full Binance kline fields; index / mark / premium rows store a shorter field set aligned with those endpoints |
| [`database.py`](database.py) | SQLAlchemy engine and `SessionLocal`; MySQL URL `mysql+pymysql://root@localhost:3306/candles` |
| [`schemas.py`](schemas.py) | Pydantic models for validation/serialization — currently focused on **one-minute** series as examples |
| [`functions.py`](functions.py) | Sketch of a **generic** `fetch_data_bulk` helper (not wired into `main.py` today) |

### How data flows

1. **Startup** — `Base.metadata.create_all(bind=engine)` ensures tables exist.
2. **Fetch functions** — Each bulk function calls `requests.get`, parses JSON klines, loads existing `open_time` values for that table, skips duplicates, then `bulk_save_objects` + `commit`.
3. **Scheduler** — On startup, `start_scheduler()` registers interval jobs for **five-minute** basic, index, mark, and premium fetchers only (other intervals exist as functions but are not scheduled by default).

```text
┌─────────────────────────────┐
│ Binance Futures testnet REST │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│ fetch_*_bulk (requests)      │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│ dedupe by open_time          │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│ MySQL (SQLAlchemy)           │
└─────────────────────────────┘
```

### Configuration constants (in code)

| Setting | Value |
|:--|:--|
| **Basic klines** | `BTCUSDT` futures klines (`BASIC_PRICE_URL`) |
| **Index price klines** | Template uses pair `ETHBTC` (`INDEX_PRICE_URL`) — confirm this matches the pair you intend to store |
| **Mark / premium** | Templates use `BTCUSDT` (`MARK_PRICE_URL`, `PREMIUM_PRICE_URL`) |

### HTTP API

| Method | Path | Response |
|:--:|:--|:--|
| `GET` | `/` | `{"status": "Running"}` |

Interactive docs when running Uvicorn: [`/docs`](http://127.0.0.1:8000/docs) · [`/redoc`](http://127.0.0.1:8000/redoc)

### Dependencies

The repo does not ship a lockfile. Core stack:

`fastapi` · `uvicorn[standard]` · `sqlalchemy` · `pymysql` · `requests` · `apscheduler` · `pydantic`

Install example:

```bash
pip install fastapi uvicorn[standard] sqlalchemy pymysql requests apscheduler pydantic
```

### Run locally

<details>
<summary><strong>Steps (click to expand)</strong></summary>

1. Create a MySQL database named `candles` (or change `DATABASE_URL` in [`database.py`](database.py)).
2. Adjust credentials in `DATABASE_URL` if required.
3. Start the app:

```bash
uvicorn main:app --reload
```

4. Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) and [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

</details>

---

## How to scale and extend

### 1. Reduce duplication (code maintainability)

The codebase repeats the same ingest pattern across many functions. **`MODEL_MAPPING`** in [`main.py`](main.py) already encodes price type → interval → model; the next step is **one parameterized** `fetch_price_bulk(db, price_type, interval)` that selects URL template from a small map, resolves the model from `MODEL_MAPPING`, and maps kline array indices to columns based on price type. That shrinks maintenance when Binance fields or intervals change.

[`functions.py`](functions.py) points in that direction but must be aligned with differences between basic (full kline) vs index/mark/premium (fewer columns) and imported types.

### 2. Scheduler and database sessions (correctness under load)

Jobs currently receive a database session obtained via `next(get_db())` inside `start_scheduler()` and reuse it across scheduled runs. For production-style scaling, **open a new session per job execution** (`SessionLocal()` in the job body, `try` / `finally` / `close`) so you avoid stale connections, threading issues, and long-lived transactions.

### 3. Operational scaling (horizontal and vertical)

| Direction | Idea |
|:--|:--|
| **Split processes** | Run ingestion in a dedicated worker; keep FastAPI for health and future read APIs |
| **Queues** | Redis / RabbitMQ / Kafka between fetch and DB to absorb spikes |
| **Async I/O** | `httpx` async or worker pools instead of blocking `requests` |
| **Rate limits** | Throttling, backoff, retries (e.g. `tenacity`) for Binance weight limits |

### 4. Data model scaling (storage and query)

Dozens of parallel tables (one per interval × type) simplify one-off prototypes but complicate migrations and analytics. A **normalized** design—e.g. a single `candles` table with columns such as `symbol`, `price_kind`, `interval`, `open_time`, OHLCV—often scales better for indexing, partitioning, and cross-interval queries. **TimescaleDB** (PostgreSQL extension) or similar time-series tooling helps with retention policies and rollups.

### 5. Real-time and production hardening

| Topic | Notes |
|:--|:--|
| **WebSockets** | Binance streams for low-latency paths beside REST backfill |
| **Idempotency** | Unique constraints on `(symbol, interval, price_kind, open_time)`; upserts |
| **Observability** | Logging, metrics (latency, inserts), alerting on scheduler failures |
| **Deployment** | Pin deps (`requirements.txt` / `pyproject.toml`), env-based secrets and `DATABASE_URL`, process manager or Docker / Kubernetes |

### 6. Extending behavior

- **Schedule more intervals** — Register jobs for additional `fetch_*` functions or drive scheduling from a config list of `(price_type, interval, seconds)`.
- **Expose read APIs** — Extend [`schemas.py`](schemas.py) for all intervals with paginated `GET` endpoints.
- **Switch to production Binance** — Change base URLs and keys only after understanding rate limits and compliance; testnet stays safer for development.

---

> This repository fits **learning and prototyping**. Configuration-driven fetchers, safer session handling, and a unified storage model are the main levers toward production-grade crypto data infrastructure.
