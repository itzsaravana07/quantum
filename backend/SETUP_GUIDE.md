# Q SYNC Backend - Complete Setup Guide

## 🎯 Quick Start (5 minutes)

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
# Copy template
cp .env .env.local

# Edit with your Supabase credentials
nano .env.local
```

### 3. Run Development Server
```bash
python run.py
# Server starts at http://localhost:8000
```

### 4. Access API Documentation
```
Swagger UI:  http://localhost:8000/docs
ReDoc:       http://localhost:8000/redoc
Health:      http://localhost:8000/health
```

---

## 🐳 Docker Setup (Production)

### 1. Build Docker Image
```bash
docker build -t qsync-backend:1.0.0 .
```

### 2. Start with Docker Compose
```bash
docker-compose up -d
```

### 3. Verify Services
```bash
# Check backend
curl http://localhost:8000/health

# Check Redis
redis-cli -h localhost ping

# View logs
docker-compose logs -f backend
```

---

## 🔧 Supabase Setup

### 1. Create Supabase Project
- Go to https://supabase.com
- Create new project
- Wait for provisioning

### 2. Get Credentials
- Dashboard → Settings → API
- Copy `URL` → `SUPABASE_URL`
- Copy `anon key` → `SUPABASE_KEY`
- Copy `service_role key` → `SUPABASE_SERVICE_ROLE_KEY`

### 3. Create Database Schema
```bash
# Option A: Using psql directly
psql -h db.XXXX.supabase.co -U postgres -d postgres -f app/db/supabase/schema.sql

# Option B: Using Supabase SQL Editor
1. Go to SQL Editor
2. Copy-paste schema.sql content
3. Execute
```

### 4. Apply RLS Policies
```bash
# In Supabase SQL Editor
psql -f app/db/supabase/policies.sql
```

---

## 🔑 JWT Configuration

### Generate Secure Secret Key
```python
import secrets
print(secrets.token_urlsafe(32))
```

Update `.env`:
```bash
JWT_SECRET_KEY=<generated-key>
SUPABASE_JWT_SECRET=<your-supabase-jwt-secret>
```

---

## 📧 Email Service Setup (Optional)

### Using Gmail SMTP
1. Enable 2-Factor Authentication in Gmail
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Update `.env`:
```bash
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=<16-char-app-password>
```

---

## 📱 SMS Service Setup (Optional - Twilio)

### 1. Create Twilio Account
- Go to https://www.twilio.com
- Sign up and verify

### 2. Get Credentials
- Dashboard → Account SID
- Generate Auth Token
- Get Phone Number

### 3. Update `.env`:
```bash
TWILIO_ACCOUNT_SID=<account-sid>
TWILIO_AUTH_TOKEN=<auth-token>
TWILIO_PHONE_NUMBER=<phone-number>
```

---

## 🧪 Testing

### Run All Tests
```bash
pytest -v
```

### Run Specific Test
```bash
pytest tests/test_auth.py -v
```

### Generate Coverage Report
```bash
pytest --cov=app --cov-report=html
open htmlcov/index.html
```

---

## 🔍 Database Management

### View Logs
```bash
docker logs -f qsync-postgres
```

### Connect to Database
```bash
# Local Postgres
psql -U qsync_user -d qsync_db -h localhost

# Supabase
psql -h db.XXXX.supabase.co -U postgres -d postgres
```

### Backup Database
```bash
pg_dump -U qsync_user -h localhost qsync_db > backup.sql
```

### Restore Database
```bash
psql -U qsync_user -h localhost qsync_db < backup.sql
```

---

## 🚀 Deployment Options

### Option 1: Heroku
```bash
# Install Heroku CLI
heroku login
heroku create qsync-backend

# Set environment variables
heroku config:set SUPABASE_URL=...
heroku config:set SUPABASE_KEY=...

# Deploy
git push heroku main
```

### Option 2: AWS ECS
```bash
# Build image
docker build -t qsync-backend:1.0.0 .

# Push to ECR
aws ecr get-login-password | docker login --username AWS --password-stdin <account>.dkr.ecr.<region>.amazonaws.com
docker tag qsync-backend:1.0.0 <account>.dkr.ecr.<region>.amazonaws.com/qsync-backend:1.0.0
docker push <account>.dkr.ecr.<region>.amazonaws.com/qsync-backend:1.0.0
```

### Option 3: Google Cloud Run
```bash
gcloud builds submit --tag gcr.io/<project-id>/qsync-backend
gcloud run deploy qsync-backend --image gcr.io/<project-id>/qsync-backend
```

---

## 🛡️ Security Checklist

- [ ] Generate strong JWT secret key
- [ ] Update all environment variables
- [ ] Enable HTTPS in production
- [ ] Configure CORS origins properly
- [ ] Set up rate limiting
- [ ] Enable database backups
- [ ] Configure secure logging
- [ ] Enable audit trails
- [ ] Use strong passwords
- [ ] Enable 2FA for admin accounts

---

## 📊 Monitoring & Metrics

### Health Check
```bash
curl http://localhost:8000/health
```

### Prometheus Metrics (if enabled)
```bash
curl http://localhost:9090/metrics
```

### View Application Logs
```bash
# Docker logs
docker-compose logs -f backend

# Application logs
tail -f ./uploads/logs/app.log
```

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find process on port 8000
lsof -i :8000

# Kill process
kill -9 <PID>
```

### Supabase Connection Failed
```bash
# Verify credentials
cat .env | grep SUPABASE

# Test connection
python -c "from supabase import create_client; print(create_client('<URL>', '<KEY>'))"
```

### Redis Connection Failed
```bash
# Check Redis is running
redis-cli ping

# Start Redis
docker-compose up -d redis
```

### Dependencies Installation Failed
```bash
# Update pip
pip install --upgrade pip

# Install with verbose output
pip install -r requirements.txt -v
```

---

## 📚 Documentation

- **API Docs**: `/docs` or `/redoc`
- **README**: See README.md
- **Architecture**: See ARCHITECTURE.md (to be created)
- **Database Schema**: See app/db/supabase/schema.sql

---

## 💡 Common Commands

```bash
# Install dependencies
make install

# Run dev server
make dev

# Run production server
make prod

# Run tests
make test

# Format code
make format

# Clean cache
make clean

# Build Docker
make docker-build

# Start Docker
make docker-up

# Stop Docker
make docker-down
```

---

## 🎓 Next Steps

1. **Read the README.md** - Project overview
2. **Explore the API** - Visit /docs in browser
3. **Run tests** - `make test`
4. **Deploy** - Choose your platform
5. **Monitor** - Set up alerts and logging

---

## 📞 Support

For issues:
1. Check troubleshooting section above
2. Review logs with `docker-compose logs`
3. Check GitHub issues
4. Contact team lead

---

**Q SYNC** - Building emergency response systems with quantum technology 🚀
