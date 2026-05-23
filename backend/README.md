# Q SYNC - Quantum-Powered Emergency Response Platform

A professional, production-grade backend for a hybrid quantum-powered, post-quantum secure emergency response platform. Built for a finalist-level hackathon project.

## 🚀 Features

### Core Capabilities
- **Voice Emergency Reporting**: AI-powered speech-to-text analysis using Whisper
- **Incident Management**: Full lifecycle management with real-time status tracking
- **Quantum-Enhanced Optimization**: Resource allocation using quantum-inspired algorithms
- **Real-time System**: WebSocket and Supabase Realtime subscriptions
- **Post-Quantum Security**: Secure logging and audit trails
- **ESP32 IoT Integration**: Direct device support with heartbeat monitoring
- **Role-Based Access Control**: Admin, Dispatcher, Responder, Hospital Staff roles
- **Analytics & Heatmaps**: Emergency distribution and response metrics

### Technical Stack
- **Framework**: FastAPI 0.109.0
- **Python**: 3.12
- **Database**: Supabase PostgreSQL + Realtime
- **Authentication**: JWT + Supabase Auth
- **Speech Recognition**: OpenAI Whisper
- **Quantum**: Qiskit + PennyLane (lightweight demo)
- **Async**: Redis, Celery, asyncio
- **Containerization**: Docker & Docker Compose

## 📋 Prerequisites

- Python 3.12+
- Docker & Docker Compose
- Supabase Account
- (Optional) Twilio for SMS
- (Optional) SMTP credentials for email

## 🛠️ Installation & Setup

### 1. Clone and Install

```bash
cd backend
pip install -r requirements.txt
```

### 2. Environment Configuration

Copy the `.env.example` template:

```bash
cp .env.example .env
```

Update `.env` with your credentials:

```bash
# Supabase
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
SUPABASE_JWT_SECRET=your-jwt-secret

# JWT
JWT_SECRET_KEY=your-super-secret-key

# Optional: Redis
REDIS_URL=redis://localhost:6379
USE_REDIS=true
```

### 3. Database Setup

Run Supabase migrations:

```bash
# Apply schema
psql -U postgres -d qsync_db -f app/db/supabase/schema.sql

# Apply RLS policies
psql -U postgres -d qsync_db -f app/db/supabase/policies.sql

# Create functions
psql -U postgres -d qsync_db -f app/db/supabase/functions.sql

# Setup triggers
psql -U postgres -d qsync_db -f app/db/supabase/triggers.sql

# Configure realtime
psql -U postgres -d qsync_db -f app/db/supabase/realtime.sql
```

### 4. Run Locally

**Development**:
```bash
python run.py
```

**Production**:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### 5. Docker Deployment

```bash
# Build and run
docker-compose up --build

# Run in background
docker-compose up -d

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down
```

## 🏗️ Architecture

### Directory Structure

```
backend/
├── app/
│   ├── api/
│   │   ├── routes/          # API endpoints
│   │   ├── middleware/      # HTTP middleware
│   │   └── dependencies/    # DI & auth
│   ├── services/
│   │   ├── ai/             # Whisper & emergency classification
│   │   ├── quantum/        # Quantum optimization
│   │   ├── optimization/   # Resource allocation
│   │   ├── security/       # PQC & audit logs
│   │   ├── realtime/       # WebSocket & subscriptions
│   │   ├── iot/            # ESP32 device handling
│   │   └── notifications/  # Email, SMS, push
│   ├── core/
│   │   ├── config.py       # Settings management
│   │   ├── security.py     # JWT & hashing
│   │   ├── supabase.py     # DB client
│   │   ├── websocket.py    # WebSocket manager
│   │   └── logger.py       # Structured logging
│   ├── models/             # SQLAlchemy models (optional)
│   ├── schemas/            # Pydantic schemas
│   ├── repositories/       # Data access layer
│   ├── utils/              # Helper functions
│   ├── exceptions/         # Custom exceptions
│   ├── workers/            # Async tasks
│   ├── monitoring/         # Metrics & health
│   └── main.py            # FastAPI app creation
├── uploads/               # File storage
├── scripts/              # Utility scripts
├── db/                  # Database migrations & seed
└── Dockerfile & docker-compose.yml
```

## 📡 API Endpoints (Examples)

### Authentication
```
POST   /api/auth/register           # Register user
POST   /api/auth/login              # Login & get tokens
POST   /api/auth/refresh            # Refresh access token
GET    /api/auth/me                 # Get current user
```

### Incidents
```
POST   /api/incidents               # Create incident
GET    /api/incidents               # List incidents
GET    /api/incidents/{id}          # Get incident details
PUT    /api/incidents/{id}          # Update incident
DELETE /api/incidents/{id}          # Delete incident
```

### Voice Processing
```
POST   /api/voice/transcribe        # Upload & transcribe audio
POST   /api/voice/emergency-analysis # Analyze for emergency
GET    /api/voice/report/{id}       # Get voice report
```

### Optimization
```
POST   /api/optimization/allocate-resources    # Optimize resource allocation
POST   /api/optimization/route                 # Optimize response route
```

### Real-time
```
WS     /ws/incidents/{incident_id}  # Subscribe to incident updates
WS     /ws/responders/{user_id}     # Subscribe to responder location
```

## 🔐 Security Features

- ✅ JWT token-based authentication
- ✅ Bcrypt password hashing (12 rounds)
- ✅ Row-level security (RLS) policies
- ✅ Secure audit logging
- ✅ CORS protection
- ✅ Rate limiting
- ✅ Request validation (Pydantic)
- ✅ HTTPS ready
- ✅ Structured logging

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test
pytest tests/test_auth.py -v
```

## 🚀 Deployment

### Heroku
```bash
heroku create qsync-backend
git push heroku main
heroku config:set SUPABASE_URL=...
```

### AWS / GCP / Azure
Use Docker image with orchestration (Kubernetes, ECS, etc.)

### Standalone
```bash
# Build Docker image
docker build -t qsync-backend:1.0.0 .

# Run container
docker run -p 8000:8000 \
  -e SUPABASE_URL=... \
  -e SUPABASE_KEY=... \
  qsync-backend:1.0.0
```

## 📊 Monitoring

- Health check: `GET /health`
- Metrics: `GET /metrics` (Prometheus format)
- OpenAPI docs: `GET /docs`
- ReDoc docs: `GET /redoc`

## 🛑 Rate Limiting

Default: 100 requests per 60 seconds per IP

Configure in `.env`:
```
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW_SECONDS=60
```

## 🔧 Troubleshooting

### Supabase connection fails
- Check `SUPABASE_URL` and `SUPABASE_KEY` in `.env`
- Verify Supabase project is active

### Whisper model download fails
- Manually download: `whisper --model base`
- Check internet connection

### Redis connection issues
- Verify Redis is running: `redis-cli ping`
- Check `REDIS_URL` in `.env`

## 📝 License

Hackathon Project - All Rights Reserved

## 👥 Support

For issues and questions, create an issue in the repository.

---

**Q SYNC** - Building the future of emergency response with quantum technology 🚀
