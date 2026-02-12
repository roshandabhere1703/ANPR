# ANPR - Automatic Number Plate Recognition

This project is a FastAPI + MySQL ANPR system organized with Clean Architecture, plus MVC and MVVM roles:
- Clean Architecture
- `core/` for entities, use cases, and ports (framework-independent business rules)
- `adapters/` for infrastructure implementations (SQLAlchemy repository, YOLO/Tesseract detector)
- `api/` for interface adapters and controllers
- MVC mapping
- Model: `core/entities/` + `database/models.py`
- View: `ui/*.html`
- Controller: `api/routes/*.py`
- MVVM mapping (API layer)
- ViewModel: `api/viewmodels/*.py` for response schemas
- View: HTTP/JSON clients + HTML pages
- ViewModel binding: FastAPI `response_model` in routes

## Requirements

- Python 3.12+
- MySQL running and reachable
- Virtual environment recommended

## Setup

1. Create and activate a virtual environment.
```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies.
```bash
pip install -r requirements.txt
```

3. Configure environment in `.env.local` (recommended when `.env` is used by virtualenv).
```env
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DB=anpr_db
ANPR_API_KEY=change-me-strong-random-key
MAX_UPLOAD_BYTES=5242880
UPLOAD_TTL_SECONDS=86400
UPLOAD_CLEANUP_INTERVAL_SECONDS=3600
COOKIE_SECURE=false
```

Note:
- If `ANPR_API_KEY` is missing, the app auto-generates one and stores it in `.env.local`.

## Run (Development)

```bash
PYTHONDONTWRITEBYTECODE=1 uvicorn main:app --host 0.0.0.0 --port 5000
```

## Routes

- `GET /` - Home page
- `GET /register` - Vehicle registration page
- `GET /attendance` - Attendance page
- `POST /api/register` - Register a vehicle
- `POST /api/mark-attendance` - Mark attendance from uploaded image

## Security

- API routes are protected by API key.
- API key can be passed through `X-API-Key` header or secure cookie.
- Uploads are restricted by extension (`.jpg`, `.jpeg`, `.png`) and size (`MAX_UPLOAD_BYTES`).
- Uploaded files are auto-removed after 24 hours by background cleanup scheduler.
# anpr
# anpr
