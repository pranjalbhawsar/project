# Project Configuration & Quick Reference

## Full Project Structure

```
Project/
├── backend/                              # Django REST API
│   ├── curated_table_backend/
│   │   ├── settings.py                   # Django settings
│   │   ├── urls.py                       # API routes
│   │   └── wsgi.py                       # WSGI config
│   ├── users/                            # User management
│   │   ├── models.py                     # CustomUser model
│   │   ├── views.py                      # Auth endpoints
│   │   ├── serializers.py                # Data validation
│   │   └── urls.py                       # User routes
│   ├── menu/                             # Menu management
│   │   ├── models.py                     # Menu models
│   │   ├── views.py                      # Menu endpoints
│   │   └── serializers.py                # Menu serializers
│   ├── reservations/                     # Reservations
│   │   ├── models.py                     # Reservation models
│   │   ├── views.py                      # Reservation endpoints
│   │   └── serializers.py                # Reservation serializers
│   ├── restaurant/                       # Restaurant info
│   │   ├── models.py                     # Info models
│   │   ├── views.py                      # Info endpoints
│   │   ├── utils.py                      # Email utilities
│   │   └── management/
│   │       └── commands/
│   │           └── populate_db.py        # Data seeding
│   ├── scripts/
│   │   ├── seed_data.py                  # Database seeding
│   │   └── initial_setup.py              # Initial setup
│   ├── manage.py                         # Django CLI
│   ├── requirements.txt                  # Dependencies
│   ├── .env.example                      # Env template
│   ├── Dockerfile                        # Container config
│   ├── docker-compose.yml                # Multi-service setup
│   ├── README.md                         # Backend docs
│   ├── QUICK_START.md                    # Setup guide
│   ├── API_DOCUMENTATION.md              # API reference
│   └── SETUP_AND_DEPLOYMENT.md           # Deployment guide
│
├── frontend/                             # HTML/JS Frontend
│   ├── assets/
│   │   ├── css/                          # Stylesheets (empty, using Tailwind)
│   │   └── js/
│   │       ├── api.js                    # API integration
│   │       └── utils.js                  # Helper functions
│   ├── pages/
│   │   ├── index.html                    # Home page
│   │   ├── menu.html                     # Menu page
│   │   ├── reservations.html             # Reservations page
│   │   ├── contact.html                  # Contact page
│   │   ├── login.html                    # Login page
│   │   └── register.html                 # Registration page
│   ├── .env.example                      # Env template
│   └── README.md                         # Frontend docs
│
├── INTEGRATION_GUIDE.md                  # Complete setup guide
└── PROJECT_STRUCTURE.md                  # This file
```

## Key Files Location Map

### Configuration Files
| File | Purpose | Location |
|------|---------|----------|
| Django Settings | Database, apps, security | `backend/curated_table_backend/settings.py` |
| Django URLs | API routing | `backend/curated_table_backend/urls.py` |
| Frontend API Config | Backend URL | `frontend/assets/js/api.js` (line 3) |
| Environment Template | Config template | `.env.example` in backend and frontend |
| Docker Compose | Multi-service setup | `backend/docker-compose.yml` |

### Database Files
| File | Purpose | Location |
|------|---------|----------|
| SQLite DB | Development database | `backend/db.sqlite3` (created after migration) |
| Migration Files | Database schema | `backend/{app}/migrations/` |
| Seed Script | Sample data | `backend/scripts/seed_data.py` |

### API Files
| File | Purpose | Location |
|------|---------|----------|
| Models | Data structure | `backend/{app}/models.py` |
| Serializers | Data validation/transformation | `backend/{app}/serializers.py` |
| Views | API endpoints | `backend/{app}/views.py` |
| URLs | Route definitions | `backend/{app}/urls.py` |
| Admin | Django admin config | `backend/{app}/admin.py` |

### Frontend Files
| File | Purpose | Location |
|------|---------|----------|
| API Module | API integration | `frontend/assets/js/api.js` |
| Utilities | Helper functions | `frontend/assets/js/utils.js` |
| Home Page | Landing page | `frontend/pages/index.html` |
| Menu Page | Menu display | `frontend/pages/menu.html` |
| Login Page | Authentication | `frontend/pages/login.html` |

## Quick Commands

### Backend Management

```bash
# Start development server
cd backend
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Access Django shell
python manage.py shell

# Populate database
python manage.py shell < scripts/seed_data.py

# Run tests
python manage.py test

# Create new app
python manage.py startapp app_name
```

### Frontend Management

```bash
# Start local server (Python)
cd frontend
python -m http.server 8080

# Start local server (Node)
http-server -p 8080
```

### Database Management

```bash
# Backup database
cp backend/db.sqlite3 backend/db.sqlite3.backup

# Reset database
rm backend/db.sqlite3
python manage.py migrate

# View database contents (using Django shell)
python manage.py shell
# Then in shell:
from users.models import CustomUser
CustomUser.objects.all()
```

## Configuration Reference

### Backend Environment Variables (.env)

```
DEBUG=True                          # Debug mode
SECRET_KEY=your-secret-key          # Django secret
ALLOWED_HOSTS=localhost,127.0.0.1   # Allowed hosts
DB_ENGINE=sqlite3                   # Database engine
DB_NAME=db.sqlite3                  # Database file
CORS_ALLOWED_ORIGINS=...            # Frontend URLs
JWT_ACCESS_TOKEN_LIFETIME=3600      # Token expiry (seconds)
JWT_REFRESH_TOKEN_LIFETIME=604800   # Refresh token expiry
```

### Frontend Environment Variables (.env)

```
VITE_API_BASE_URL=http://localhost:8000/api
VITE_FRONTEND_URL=http://localhost:3000
VITE_DEBUG=false
VITE_APP_NAME=Dhurandhar Hotel
```

## Port Reference

| Service | Port | URL |
|---------|------|-----|
| Django Backend | 8000 | http://localhost:8000 |
| Django Admin | 8000 | http://localhost:8000/admin |
| Frontend (Python) | 8080 | http://localhost:8080 |
| Frontend (Node) | 8080 | http://localhost:8080 |
| PostgreSQL | 5432 | localhost:5432 |
| Redis | 6379 | localhost:6379 |

## API Endpoints Summary

### Authentication
```
POST   /api/token/                  Get JWT tokens
POST   /api/token/refresh/          Refresh token
POST   /api/users/register/         Register user
GET    /api/users/users/me/         Get current user
PATCH  /api/users/users/me/         Update profile
```

### Menu
```
GET    /api/menu/categories/        List categories
GET    /api/menu/items/             List items
GET    /api/menu/items/featured/    Featured items
GET    /api/menu/items/seasonal/    Seasonal items
```

### Reservations
```
POST   /api/reservations/reservations/      Create reservation
GET    /api/reservations/reservations/      List reservations
GET    /api/reservations/available-slots/   Check slots
GET    /api/reservations/hours/             Get hours
```

### Restaurant
```
GET    /api/restaurant/profile/             Get info
POST   /api/restaurant/inquiries/           Submit inquiry
POST   /api/restaurant/newsletter/subscribe/ Newsletter
POST   /api/restaurant/reviews/             Submit review
```

## Important Models

### User Model
- Email (unique identifier)
- First Name
- Last Name
- Phone
- Role (customer, staff, admin)
- Dietary Restrictions
- Newsletter Subscription

### Menu Item Model
- Name
- Description
- Price
- Category (Foreign Key)
- Is Vegetarian
- Is Vegan
- Allergens
- Is Available

### Reservation Model
- User (Foreign Key)
- Date
- Time
- Party Size
- Status (pending, confirmed, completed, cancelled)
- Special Requests
- Confirmation Token

### Restaurant Profile Model
- Name
- Address
- Phone
- Email
- Opening Year
- Cuisine Type
- Chef Bio
- Social Media Links

## Database Schema Key Relationships

```
User
  ├── has many: Reservation
  ├── has many: Review
  └── has many: ContactInquiry

MenuCategory
  └── has many: MenuItem

MenuItem
  ├── belongs to: MenuCategory
  ├── has many: PairingRecommendation
  └── has many: Ingredient (through)

Reservation
  ├── belongs to: User
  ├── belongs to: TimeSlot
  └── has many: ReservationHistory

RestaurantProfile
  ├── has many: ContactInquiry
  ├── has many: BlogPost
  └── has many: Review
```

## File Modification Guide

### To Add Frontend Pages
1. Create HTML file in `frontend/pages/`
2. Include: `<script src="../assets/js/api.js"></script>`
3. Include: `<script src="../assets/js/utils.js"></script>`
4. Use API methods to fetch data

### To Add API Endpoints
1. Create model in `app/models.py`
2. Create serializer in `app/serializers.py`
3. Create viewset in `app/views.py`
4. Add route in `app/urls.py`
5. Register in `app/admin.py`

### To Customize Styling
- Edit Tailwind config in HTML `<script id="tailwind-config">`
- Modify color values in theme.extend.colors
- All CSS is inlined via Tailwind CDN

## Deployment Checklist

Before deploying to production:

### Backend
- [ ] Update SECRET_KEY in .env
- [ ] Set DEBUG=False
- [ ] Update ALLOWED_HOSTS with domain
- [ ] Update CORS_ALLOWED_ORIGINS with frontend domain
- [ ] Set up PostgreSQL database
- [ ] Configure email settings
- [ ] Set HTTPS/SSL certificate
- [ ] Set up static file serving (WhiteNoise or Nginx)
- [ ] Configure logging
- [ ] Set up backups
- [ ] Run security checks: `python manage.py check --deploy`

### Frontend
- [ ] Update API_BASE_URL to production backend
- [ ] Update CORS settings on backend
- [ ] Test all pages thoroughly
- [ ] Verify responsive design
- [ ] Test on multiple browsers
- [ ] Set up CDN for static assets
- [ ] Enable gzip compression
- [ ] Set up analytics (if needed)

## Useful Django Management Commands

```bash
# Check for issues
python manage.py check

# Show SQL for migration
python manage.py sqlmigrate app_name 0001

# Show current migrations
python manage.py showmigrations

# Make an empty migration
python manage.py makemigrations --empty app_name --name migration_name

# Load fixture data
python manage.py loaddata fixture_name

# Dump fixture data
python manage.py dumpdata app_name > fixture_name.json

# Clear cache
python manage.py clear_cache

# Run management command
python manage.py shell
```

## Logging & Debugging

### Enable Debug Mode
In `.env`:
```
DEBUG=True
```

### Check Logs
```
backend/logs/debug.log
```

### Browser DevTools (Frontend)
- F12 to open DevTools
- Console: JavaScript errors and logs
- Network: API calls and responses
- Application: LocalStorage for tokens

### Django Admin Debug
```python
# In Django shell
python manage.py shell
from app.models import Model
Model.objects.all()
```

## Version Information

- **Python**: 3.8+
- **Django**: 4.2
- **Django REST Framework**: 3.14
- **SimpleJWT**: 5.3
- **Tailwind CSS**: Latest via CDN
- **Material Symbols**: Latest via CDN

## Quick Troubleshooting

| Issue | Solution |
|-------|----------|
| CORS Error | Update CORS_ALLOWED_ORIGINS in backend .env |
| API Not Found | Check API URL in frontend/assets/js/api.js |
| Migration Error | Run `python manage.py makemigrations` then `migrate` |
| Port Already In Use | Use different port or kill process |
| Module Not Found | Activate venv and `pip install -r requirements.txt` |
| Database Locked | Restart Django server |

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Tailwind CSS](https://tailwindcss.com/)
- [JWT Authentication](https://jwt.io/)
- [Material Design Icons](https://fonts.google.com/icons)

## Support & Contact

For issues:
1. Check INTEGRATION_GUIDE.md for setup issues
2. Check backend/README.md for backend issues
3. Check frontend/README.md for frontend issues
4. Review API_DOCUMENTATION.md for API details
5. Check browser console for client-side errors
6. Check Django logs for server-side errors

---

**Last Updated**: January 2024
