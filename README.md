# IndutriX — Marketplace for Industrial Equipment

Backend skeleton: FastAPI + SQLModel + PostgreSQL + JWT auth.

## Stack

- Python 3.12, FastAPI (async)
- SQLModel / SQLAlchemy 2.0, asyncpg driver
- PostgreSQL 16 (Docker)
- JWT via python-jose, bcrypt via passlib
- Pydantic v2 / pydantic-settings

## Quick Start

```bash
# 1. Copy env file
cp .env.example .env

# 2. Build and run
docker-compose up --build
```

API is available at http://localhost:8000  
Interactive docs: http://localhost:8000/docs

## Testing the 5 acceptance criteria

All examples use curl. You can also use /docs in the browser.

### 1. Health check
```bash
curl http://localhost:8000/health
# → {"status":"ok"}
```

### 2. Register a user
```bash
curl -s -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"buyer@example.com","password":"secret123"}' | python3 -m json.tool
# → UserRead object (no password field)
```

### 3. Login — get access token
```bash
TOKEN=$(curl -s -X POST http://localhost:8000/auth/login \
  -F "username=buyer@example.com" \
  -F "password=secret123" | python3 -c "import sys,json; print(json.load(sys.stdin)['access_token'])")
echo $TOKEN
```

### 4. Get current user (authenticated)
```bash
curl -s http://localhost:8000/users/me \
  -H "Authorization: Bearer $TOKEN" | python3 -m json.tool
# → UserRead with id, email, account_type, is_active, created_at
```

### 5. Get current user (no token) — expect 401
```bash
curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/users/me
# → 401
```

## Project structure

```
app/
├── main.py                  # FastAPI app, lifespan (init_db), /health
├── core/
│   ├── config.py            # pydantic-settings: DATABASE_URL, SECRET_KEY, etc.
│   └── security.py          # hash_password, verify_password, create_access_token, decode_token
├── db/
│   └── session.py           # async engine, get_session dependency, init_db()
├── models/
│   └── user.py              # User SQLModel table, AccountType enum
├── schemas/
│   └── user.py              # UserCreate, UserRead, Token
├── crud/
│   └── user.py              # get_user_by_email, create_user
└── api/
    ├── deps.py              # get_current_user dependency (OAuth2 Bearer)
    └── routers/
        ├── auth.py          # POST /auth/register, POST /auth/login
        └── users.py         # GET /users/me
docker-compose.yml
Dockerfile
.env.example
requirements.txt
```

## What's done / what's next

### Done today (day 1)
- Project skeleton with full async FastAPI + SQLModel setup
- PostgreSQL in Docker with healthcheck
- User model with `AccountType` enum (buyer / seller / service / admin)
- Password hashing (bcrypt) and JWT access tokens (HS256)
- `POST /auth/register` — create user, return UserRead (no password)
- `POST /auth/login` — OAuth2PasswordRequestForm → access token
- `GET /users/me` — protected endpoint, returns current user
- `GET /health` — liveness check

### Remaining (week 2+)
| Item | Notes |
|------|-------|
| **Alembic migrations** | Replace `create_all` with proper schema migrations |
| **Company model** | Seller/service accounts linked to a company entity |
| **Role-based access** | `require_role` dependency using `AccountType` enum |
| **Refresh tokens** | Separate short-lived access + long-lived refresh token flow |
| **Logout / token blacklist** | Redis-backed token invalidation |
| **Listing model** | Core marketplace entity (equipment listings) |
| **Email verification** | Confirm email on registration before activating account |
| **Rate limiting** | Protect /auth endpoints from brute force |
