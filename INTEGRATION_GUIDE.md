# Frontend & Backend Integration Guide

## Quick Start: Running Full Application Locally

This guide walks you through setting up both the Django backend and the frontend HTML/JavaScript application.

## Prerequisites

- Python 3.8+ installed
- pip package manager
- Git (optional)
- A modern web browser
- Optional: PostgreSQL (for production-like setup)

## Step 1: Backend Setup (Django)

### 1.1 Navigate to Backend Directory

```bash
cd backend
```

### 1.2 Create Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 1.3 Install Dependencies

```bash
pip install -r requirements.txt
```

### 1.4 Create .env File

Copy the example environment file:
```bash
cp .env.example .env
```

Update `.env` with your settings:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8080,http://127.0.0.1:3000
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_LIFETIME=3600
JWT_REFRESH_TOKEN_LIFETIME=604800
```

### 1.5 Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 1.6 Create Superuser

```bash
python manage.py createsuperuser
# Follow prompts to create admin user
```

### 1.7 Seed Database (Optional)

Populate with sample data:
```bash
python manage.py shell < scripts/seed_data.py
```

### 1.8 Start Development Server

```bash
python manage.py runserver
```

Backend should now be running at: **http://localhost:8000**

### 1.9 Access Admin Panel

Navigate to: http://localhost:8000/admin
Login with your superuser credentials

## Step 2: Frontend Setup (HTML/JavaScript)

### 2.1 Navigate to Frontend Directory

```bash
cd ../frontend
```

### 2.2 Start Web Server

**Option A: Python (Recommended)**

```bash
# Python 3
python -m http.server 8080

# Python 2 (if using older version)
python -m SimpleHTTPServer 8080
```

**Option B: Node.js HTTP Server**

```bash
# Install globally (first time only)
npm install -g http-server

# Start server
http-server -p 8080
```

**Option C: Using VS Code Live Server**
1. Install "Live Server" extension
2. Right-click `pages/index.html`
3. Select "Open with Live Server"

Frontend is now running at: **http://localhost:8080**

## Step 3: Verify Integration

### 3.1 Test Backend API

Open your browser and navigate to:
```
http://localhost:8000/api/
```

You should see the Django REST Framework API root page.

### 3.2 Test Frontend

Open your browser and navigate to:
```
http://localhost:8080/pages/index.html
```

You should see the home page.

### 3.3 Test API Connection

1. Click on "Menu" in the navigation
2. You should see the restaurant menu loading from the API
3. Check browser DevTools (F12) → Network tab to see API calls

## Step 4: Create Test Account

1. Navigate to: `http://localhost:8080/pages/register.html`
2. Fill in registration form with:
   - Full Name: `John Demo`
   - Email: `john@example.com`
   - Password: `testpass123`
   - Confirm Password: `testpass123`
3. Click "Create Account"
4. You should be redirected to login page
5. Use same email/password to login

## Complete Integration Checklist

- [ ] Backend running on port 8000
- [ ] Frontend running on port 8080
- [ ] CORS configured in backend
- [ ] Menu items loading in frontend
- [ ] User registration working
- [ ] User login working
- [ ] Reservation booking working
- [ ] Contact form submitting
- [ ] Newsletter signup working

## API Endpoints Quick Reference

### Authentication
- `POST /api/token/` - Get JWT tokens
- `POST /api/token/refresh/` - Refresh access token
- `POST /api/users/register/` - Register new user

### Menu
- `GET /api/menu/categories/` - List menu categories
- `GET /api/menu/items/` - List menu items
- `GET /api/menu/items/featured/` - Featured items
- `GET /api/menu/items/seasonal/` - Seasonal items

### Reservations
- `POST /api/reservations/reservations/` - Create reservation
- `GET /api/reservations/reservations/` - List user reservations
- `GET /api/reservations/available-slots/` - Check availability
- `GET /api/reservations/hours/` - Get restaurant hours

### Restaurant
- `GET /api/restaurant/profile/` - Get restaurant info
- `POST /api/restaurant/inquiries/` - Submit inquiry
- `POST /api/restaurant/newsletter/subscribe/` - Subscribe to newsletter
- `POST /api/restaurant/reviews/` - Submit review

## Troubleshooting

### Backend Won't Start

**Error: `ModuleNotFoundError: No module named 'django'`**
```bash
# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install requirements again
pip install -r requirements.txt
```

**Error: `Address already in use`**
```bash
# Use different port
python manage.py runserver 8001
```

### Frontend CORS Errors

**Error: `Access to XMLHttpRequest blocked by CORS policy`**

1. Check backend `.env`:
   ```
   CORS_ALLOWED_ORIGINS=http://localhost:8080,http://127.0.0.1:8080
   ```

2. Restart Django server:
   ```bash
   python manage.py runserver
   ```

3. Clear browser cache (Ctrl+Shift+Delete or Cmd+Shift+Delete)

### Menu Not Loading

1. Check browser DevTools Console (F12)
2. Look for JavaScript errors
3. Check Network tab for API calls
4. Verify backend is running
5. Test API directly: `http://localhost:8000/api/menu/categories/`

### Unable to Make Reservations

1. Login first (required for reservations)
2. Check if restaurant hours are configured
3. Try a future date (not today or past dates)
4. Check browser console for errors

## Development Tools

### Django Admin

Access at `http://localhost:8000/admin`

Manage:
- Users
- Menu items and categories
- Restaurant information
- Reservations
- Reviews

### API Testing Tools

**Postman**
- Free API testing tool
- Test endpoints before integrating to frontend
- Can save requests and collections

**cURL**
```bash
# Get JWT token
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123"}'

# Use token in request
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:8000/api/users/users/me/
```

### Browser DevTools

F12 to open in any browser:
- **Console**: See JavaScript errors and logs
- **Network**: Monitor API calls and responses
- **Application**: View localStorage for stored tokens
- **Responsive Design**: Test mobile layouts

## File Permissions

If running on Linux/macOS and database file has permissions issues:

```bash
touch db.sqlite3
chmod 666 db.sqlite3
chmod 755 .
```

## Stopping Services

**Backend (Django):**
```bash
# Press Ctrl+C in terminal running Django server
```

**Frontend (Web Server):**
```bash
# Press Ctrl+C in terminal running web server
```

## Production Deployment

See `SETUP_AND_DEPLOYMENT.md` in the backend directory for production deployment instructions (Gunicorn, Nginx, SSL, etc.)

## Next Steps

1. **Customize**: Edit HTML/CSS to match your brand
2. **Add Features**: Expand API endpoints and integrate to frontend
3. **Test**: Use browser DevTools and API testing tools
4. **Deploy**: Follow production deployment guide

## Support & Documentation

- Backend Documentation: See `backend/README.md` and `backend/API_DOCUMENTATION.md`
- Frontend Documentation: See `frontend/README.md`
- API Routes: `backend/curated_table_backend/urls.py`

## Common Commands

```bash
# Backend
cd backend
source venv/bin/activate (macOS/Linux) or venv\Scripts\activate (Windows)
python manage.py runserver
python manage.py migrate
python manage.py createsuperuser
python manage.py shell

# Frontend
cd frontend
python -m http.server 8080
http-server -p 8080

# Virtual Environment
python -m venv venv
source venv/bin/activate
deactivate
```

---

**Ready to go!** Your complete restaurant management system should now be running locally with full frontend-backend integration.
