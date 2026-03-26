# Django Backend - Complete Setup & Deployment Guide

## Project Overview

**Dhurandhar Hotel** is a high-end restaurant web application. This is the Django REST Framework backend API that powers both the frontend and admin panel.

### Technology Stack
- **Framework**: Django 4.2 with Django REST Framework
- **Database**: SQLite (development) / PostgreSQL (production)
- **Authentication**: JWT (SimpleJWT)
- **Task Queue**: Celery (optional)
- **Caching**: Redis (optional)
- **Server**: Gunicorn
- **Web Server**: Nginx (recommended for production)

### Key Features
✓ Custom User Management with Roles  
✓ Complete Menu Management System  
✓ Table Reservation System with Availability  
✓ Restaurant Information & Contact Forms  
✓ Newsletter Subscription System  
✓ Blog/Editorial Content Management  
✓ Customer Reviews & Ratings  
✓ JWT-based Authentication  
✓ CORS Support  
✓ RESTful API with Comprehensive Documentation  

---

## Architecture Overview

```
Frontend (React/Vue)
        ↓
    REST API (Django)
        ↓
    Database (PostgreSQL/SQLite)
        ↓
     Cache (Redis)
        ↓
    Email Service (SMTP)
```

### API Structure
```
/api/
├── token/              # JWT Authentication
├── users/              # User Management (registration, profile, password)
├── menu/               # Menu Categories, Items, Ingredients
├── reservations/       # Reservations, Time Slots, Hours
└── restaurant/         # Restaurant Info, Inquiries, Reviews, Blog
```

---

## Installation Steps

### Prerequisites
- Python 3.9+
- pip package manager
- Virtual environment (venv)

### Full Installation

```bash
# 1. Navigate to backend
cd backend

# 2. Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env if needed (optional for development)

# 5. Run migrations
python manage.py makemigrations
python manage.py migrate

# 6. Create admin user
python manage.py createsuperuser

# 7. Load sample data (optional)
python manage.py shell < scripts/seed_data.py

# 8. Start server
python manage.py runserver
```

Access application at:
- API: http://localhost:8000/api/
- Admin: http://localhost:8000/admin/

---

## Database Schema

### Users App
```
CustomUser
├── username (unique)
├── email (unique)
├── password
├── first_name
├── last_name
├── phone
├── role (customer, staff, admin)
├── profile_image
├── bio
├── dietary_restrictions
├── is_newsletter_subscribed
├── created_at
└── updated_at
```

### Menu App
```
MenuCategory
├── name (unique)
├── description
├── display_order
└── is_active

MenuItem
├── category (FK)
├── name
├── description
├── price
├── image
├── is_vegetarian
├── is_vegan
├── allergens
├── is_available
├── is_featured
└── display_order

MenuIngredient
├── name (unique)
├── description
├── source_region
├── seasonal_availability
├── is_organic
└── created_at

PairingRecommendation
├── menu_item (FK)
├── beverage_name
├── beverage_type
├── description
└── pairing_notes
```

### Reservations App
```
Reservation
├── user (FK)
├── date
├── time
├── party_size
├── status (pending, confirmed, completed, cancelled, no_show)
├── special_requests
├── dietary_notes
├── table_assigned
├── confirmation_token
├── reminder_sent
├── created_at
└── updated_at

ReservationHistory
├── reservation (FK)
├── status_from
├── status_to
├── changed_by (FK)
├── reason
└── created_at

TimeSlot
├── day_of_week (0-6)
├── start_time
├── end_time
├── max_capacity
└── is_active

RestaurantHours
├── day_of_week
├── opening_time
├── closing_time
├── is_closed
```

### Restaurant App
```
RestaurantProfile
├── name
├── description
├── address
├── phone
├── email
├── latitude/longitude
├── founder_info
├── images (logo, featured)
├── social_media
├── about_text
├── total_seats
└── is_active

ContactInquiry
├── name
├── email
├── phone
├── inquiry_type
├── subject
├── message
├── is_read
├── response
└── timestamps

NewsletterSubscription
├── email (unique)
├── first_name
├── is_active
└── timestamps

BlogPost
├── title
├── slug (unique)
├── excerpt
├── content
├── featured_image
├── author
├── category
├── is_published
└── timestamps

Review
├── name
├── email
├── rating (1-5)
├── review_text
├── is_approved
├── is_featured
└── created_at
```

---

## API Endpoints Quick Reference

### Authentication
```
POST   /api/token/                    # Get JWT token
POST   /api/token/refresh/            # Refresh token
```

### Users
```
POST   /api/users/register/             # Register
GET    /api/users/users/me/            # Current user
PATCH  /api/users/users/{id}/          # Update profile
POST   /api/users/users/change_password/
POST   /api/users/users/subscribe_newsletter/
```

### Menu
```
GET    /api/menu/categories/           # List categories
GET    /api/menu/items/                # List items
GET    /api/menu/items/{id}/           # Item details
GET    /api/menu/items/seasonal/       # Seasonal items
GET    /api/menu/ingredients/          # Ingredients
```

### Reservations
```
POST   /api/reservations/reservations/  # Create
GET    /api/reservations/reservations/  # List user's
GET    /api/reservations/reservations/upcoming/
POST   /api/reservations/reservations/{id}/cancel/
GET    /api/reservations/available-slots/
GET    /api/reservations/time-slots/
GET    /api/reservations/hours/
```

### Restaurant
```
GET    /api/restaurant/profile/        # Restaurant info
POST   /api/restaurant/inquiries/      # Contact form
POST   /api/restaurant/newsletter/subscribe/
GET    /api/restaurant/blog/           # Blog posts
GET    /api/restaurant/reviews/        # Reviews
```

For complete API documentation, see `API_DOCUMENTATION.md`

---

## Configuration

### settings.py Key Settings

```python
# Debug mode (False in production!)
DEBUG = True

# All allowed request origins
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Database configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# CORS allowed origins
CORS_ALLOWED_ORIGINS = [
    'http://localhost:3000',
    'http://127.0.0.1:3000',
]

# JWT settings
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
}

# Email backend
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### Environment Variables (.env)

```
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
CORS_ALLOWED_ORIGINS=http://localhost:3000
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

---

## Development Workflow

### Adding a New Feature

1. **Create Migration**
   ```bash
   python manage.py makemigrations
   ```

2. **Apply Migration**
   ```bash
   python manage.py migrate
   ```

3. **Create Tests**
   ```bash
   # Edit app_name/tests.py
   python manage.py test app_name
   ```

4. **Develop Feature**
   - Add models, serializers, views
   - Add URLs
   - Add admin configuration

5. **Test API**
   ```bash
   python manage.py runserver
   # Test endpoints with curl or Postman
   ```

### Running Tests
```bash
# All tests
python manage.py test

# Specific app
python manage.py test menu

# Specific test class
python manage.py test menu.tests.MenuItemTestCase

# With verbose output
python manage.py test -v 2
```

---

## Production Deployment

### Deployment Checklist

- [ ] Set `DEBUG=False`
- [ ] Generate new `SECRET_KEY`
- [ ] Update `ALLOWED_HOSTS` with domain
- [ ] Configure `CORS_ALLOWED_ORIGINS`
- [ ] Set up PostgreSQL database
- [ ] Configure email service (SendGrid, AWS SES, etc.)
- [ ] Enable HTTPS/SSL
- [ ] Set up static file serving
- [ ] Configure logging
- [ ] Set up monitoring
- [ ] Configure backups
- [ ] Run `collectstatic`
- [ ] Run migrations
- [ ] Set up Gunicorn
- [ ] Configure Nginx

### Database Migration for Production

```bash
# Export data from SQLite (if migrating)
python manage.py dumpdata > data.json

# Create PostgreSQL database
createdb -U postgres -h localhost curated_table

# Update DATABASE_URL in .env
DATABASE_URL=postgresql://user:password@localhost:5432/curated_table

# Run migrations
python manage.py migrate

# Load data
python manage.py loaddata data.json
```

### Running with Gunicorn

```bash
# Install gunicorn
pip install gunicorn

# Run
gunicorn curated_table_backend.wsgi:application \
  --bind 0.0.0.0:8000 \
  --workers 4 \
  --worker-class sync \
  --timeout 120
```

### Nginx Configuration

```nginx
upstream django_app {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name yourdomain.com;

    client_max_body_size 100M;

    location /static/ {
        alias /app/staticfiles/;
    }

    location /media/ {
        alias /app/media/;
    }

    location / {
        proxy_pass http://django_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Docker Deployment

```bash
# Build image
docker build -t curated-table-backend .

# Run container
docker run -d \
  -p 8000:8000 \
  -e SECRET_KEY=your-key \
  -e DEBUG=False \
  -v /app/media:/app/media \
  --name curated-table \
  curated-table-backend

# Or use docker-compose
docker-compose up -d
```

---

## Monitoring & Maintenance

### Common Issues

**Issue**: "ModuleNotFoundError"
```bash
# Solution: Activate virtual environment
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

**Issue**: Database migration errors
```bash
# Check status
python manage.py showmigrations

# Reset migrations (dev only)
python manage.py migrate app_name zero

# Recreate
python manage.py makemigrations
python manage.py migrate
```

**Issue**: Static files not loading
```bash
python manage.py collectstatic --noinput
```

### Performance Optimization

1. **Database Indexing**: Add indexes to frequently queried fields
2. **Caching**: Implement Redis caching for menu items
3. **Pagination**: All list endpoints are paginated by default
4. **Query Optimization**: Use `select_related()` and `prefetch_related()`

### Security Best Practices

- ✓ Never commit `.env` file
- ✓ Rotate `SECRET_KEY` regularly
- ✓ Use HTTPS in production
- ✓ Validate all input
- ✓ Use Django security middleware
- ✓ Keep dependencies updated
- ✓ Use strong database passwords
- ✓ Implement rate limiting
- ✓ Set up CSRF protection
- ✓ Monitor for vulnerabilities

---

## Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [DRF Documentation](https://www.django-rest-framework.org/)
- [JWT Documentation](https://simple-jwt.readthedocs.io/)
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - Complete API Reference
- [QUICK_START.md](QUICK_START.md) - Quick Setup Guide
- [README.md](README.md) - Project Overview

---

## Support & Troubleshooting

### Getting Help

1. Check `API_DOCUMENTATION.md` for endpoint details
2. Review `QUICK_START.md` for setup issues
3. Check Django logs: `logs/debug.log`
4. Use Django shell for debugging:
   ```bash
   python manage.py shell
   ```

### Reporting Issues

Include:
- Python version
- Django version
- Error message and traceback
- Steps to reproduce
- Environment (development/production)

---

## Version History

- **1.0.0** (2024-01-15): Initial release
  - User management system
  - Menu management with ingredients
  - Reservation system
  - Restaurant info pages
  - Contact & newsletter
  - Customer reviews

---

Created with ❤️ for Dhurandhar Hotel
