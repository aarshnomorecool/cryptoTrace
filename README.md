# CryptoTrace MVP

CryptoTrace is a full-stack MVP for recording, monitoring, and analyzing P2P crypto transactions for AML and fraud investigations.

## What is included

- FastAPI backend with JWT auth and RBAC (Admin, Exchange, Investigator)
- KYC verification with SHA-256 hash + AES-encrypted payload storage
- Wallet linkage and history lookup
- Transaction recording with Ethereum Sepolia hash validation
- Rule-based risk scoring (0-100) + lightweight anomaly score
- Suspicious activity alerts and blacklist management
- Graph relationship API and Cytoscape visualization
- Consortium intelligence sharing API
- Law-enforcement style dashboard and CSV/PDF export
- Docker Compose setup (PostgreSQL + Neo4j + backend + frontend)

## Project structure

- `backend/` FastAPI API
- `frontend/` React + Tailwind application
- `docker-compose.yml` full local stack

## API endpoints

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `POST /api/v1/kyc/verify`
- `POST /api/v1/wallet/add`
- `GET /api/v1/wallet/{address}`
- `POST /api/v1/transaction/record`
- `GET /api/v1/transaction/{tx_hash}`
- `POST /api/v1/blacklist/add`
- `GET /api/v1/alerts`
- `GET /api/v1/graph/{wallet}`
- `GET /api/v1/reports/transactions.csv`
- `GET /api/v1/reports/transactions.pdf`
- `POST /api/v1/consortium/share`
- `GET /api/v1/consortium/intel`

## Run with Docker

1. From the repo root, start everything:

```bash
docker compose up --build
```

2. Open frontend:

- http://localhost:5173

3. Backend API docs:

- http://localhost:8000/docs

## Run without Docker

### Backend

```bash
cd backend
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Default workflow

1. Register an Exchange user and login.
2. Submit KYC via `/kyc/verify`.
3. Link wallets via `/wallet/add`.
4. Add a suspicious wallet to blacklist.
5. Record transaction hashes from Sepolia.
6. Review alerts, graph traces, and export reports.

## Notes

- For production, replace `SECRET_KEY` and `ENCRYPTION_KEY`.
- HTTPS, external KMS, and hardened secrets management should be added for live deployment.
- Neo4j is provisioned in Compose; current graph endpoint uses relational transaction data for MVP simplicity.
