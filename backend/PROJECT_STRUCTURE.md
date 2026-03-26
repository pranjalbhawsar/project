# Backend Project Structure Summary

## Directory Tree

```
backend/
│
├── curated_table_backend/              # Main Django project
│   ├── __init__.py
│   ├── settings.py                     # Main settings (4 apps, JWT, CORS, etc.)
│   ├── urls.py                         # Main URL routing
│   ├── wsgi.py                         # WSGI application for production
│
├── users/                              # User management app
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py                        # Admin panel configuration
│   ├── apps.py
│   ├── models.py                       # CustomUser model with roles
│   ├── views.py                        # User registration, profile, password
│   ├── serializers.py                  # User DRF serializers
│   ├── urls.py                         # User API endpoints
│
├── menu/                               # Menu management app
│   ├── migrations/
│   ├── tests.py                        # Unit tests for menu
│   ├── __init__.py
│   ├── admin.py                        # Menu admin panel
│   ├── apps.py
│   ├── models.py                       # Categories, Items, Ingredients, Pairings
│   ├── views.py                        # Menu endpoints (featured, seasonal, search)
│   ├── serializers.py                  # Menu serializers
│   ├── urls.py                         # Menu API endpoints
│
├── reservations/                       # Reservation system app
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py                        # Reservation admin panel
│   ├── apps.py
│   ├── models.py                       # Reservation, History, TimeSlots, Hours
│   ├── views.py                        # Reservation endpoints, availability
│   ├── serializers.py                  # Reservation serializers
│   ├── urls.py                         # Reservation API endpoints
│
├── restaurant/                         # Restaurant info app
│   ├── migrations/
│   ├── management/
│   │   ├── commands/
│   │   │   ├── __init__.py
│   │   │   └── populate_db.py          # Management command for sample data
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py                        # Restaurant admin panel
│   ├── apps.py
│   ├── models.py                       # Profile, Inquiries, Newsletter, Blog, Reviews
│   ├── views.py                        # Restaurant endpoints
│   ├── serializers.py                  # Restaurant serializers
│   ├── urls.py                         # Restaurant API endpoints
│   └── utils.py                        # Email utilities
│
├── scripts/                            # Utility scripts
│   ├── __init__.py
│   ├── seed_data.py                    # Database seeding script
│   └── initial_setup.py                # Initial setup script
│
├── logs/                               # Application logs (auto-created)
│   └── debug.log
│
├── media/                              # Uploaded files (auto-created)
├── staticfiles/                        # Collected static files (auto-created)
│
├── manage.py                           # Django management utility
├── requirements.txt                    # Python dependencies
├── .env.example                        # Environment template
├── .gitignore                          # Git ignore rules
├── Dockerfile                          # Docker image configuration
├── docker-compose.yml                  # Docker Compose setup
├── api_utils.py                        # API response utilities
│
├── README.md                           # Project overview
├── QUICK_START.md                      # Quick start guide
├── API_DOCUMENTATION.md                # Complete API documentation
└── SETUP_AND_DEPLOYMENT.md            # Setup & deployment guide
```

## File Descriptions

### Core Configuration
- **manage.py**: Entry point for Django management commands
- **settings.py**: Django configuration (database, apps, security, JWT, CORS)
- **urls.py**: Main URL routing configuration
- **wsgi.py**: WSGI application for production servers
- **requirements.txt**: All Python dependencies

### Models (Database)

#### Users App
- **CustomUser**: Extended user model with roles, dietary info, profile image

#### Menu App
- **MenuCategory**: Restaurant menu sections
- **MenuItem**: Individual menu items with pricing and details
- **MenuIngredient**: Ingredient sourcing information
- **PairingRecommendation**: Wine/beverage pairings

#### Reservations App
- **Reservation**: Customer table bookings
- **ReservationHistory**: Track status changes
- **TimeSlot**: Available dining time slots
- **RestaurantHours**: Operating hours per day

#### Restaurant App
- **RestaurantProfile**: Business information
- **ContactInquiry**: Customer inquiries
- **NewsletterSubscription**: Email subscribers
- **BlogPost**: Editorial content
- **Review**: Customer reviews

### API Views & Serializers

Each app includes:
- **views.py**: ViewSets and generic views for API endpoints
- **serializers.py**: DRF serializers for data validation/transformation
- **urls.py**: API endpoint routing
- **admin.py**: Django admin panel configuration

### Utilities
- **api_utils.py**: Response formatting utilities
- **restaurant/utils.py**: Email sending utilities
- **restaurant/management/commands/**: Django management commands

### Documentation
- **README.md**: Project overview and features
- **QUICK_START.md**: Installation and setup guide
- **API_DOCUMENTATION.md**: Complete API reference with examples
- **SETUP_AND_DEPLOYMENT.md**: Production deployment guide

### Deployment
- **Dockerfile**: Container image specification
- **docker-compose.yml**: Multi-service Docker setup
- **.env.example**: Environment variables template
- **.gitignore**: Git ignore rules

### Development
- **scripts/seed_data.py**: Populate database with sample data
- **scripts/initial_setup.py**: Create initial users and groups
- **menu/tests.py**: Unit tests

## Key Features

### Authentication System
✓ JWT-based authentication (SimpleJWT)  
✓ Custom user model with roles (customer, staff, admin)  
✓ User registration and profile management  
✓ Password reset functionality  
✓ Newsletter subscription tracking  

### Menu Management
✓ Dynamic categories and menu items  
✓ Pricing and availability tracking  
✓ Dietary restriction labels (vegetarian, vegan)  
✓ Allergen tracking  
✓ Ingredient sourcing information  
✓ Wine/beverage pairing recommendations  
✓ Featured and seasonal items highlighting  

### Reservation System
✓ Table availability checking  
✓ Booking with confirmation tokens  
✓ Reservation status tracking (pending, confirmed, completed, cancelled)  
✓ Restaurant hours configuration  
✓ Time slot management  
✓ Dietary notes and special requests  
✓ Reservation history audit trail  

### Restaurant Information
✓ Restaurant profile and details  
✓ Contact inquiry system  
✓ Newsletter subscription management  
✓ Blog/editorial content  
✓ Customer review system with ratings  
✓ Review moderation and featuring  

### API Features
✓ CORS support for frontend integration  
✓ Pagination on all list endpoints  
✓ Search and filtering capabilities  
✓ Comprehensive error handling  
✓ JWT token refresh  
✓ Admin-only operations  

## Technology Stack

- **Backend Framework**: Django 4.2
- **API Framework**: Django REST Framework 3.14
- **Authentication**: SimpleJWT 5.3
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **Task Queue**: Celery (optional)
- **Caching**: Redis (optional)
- **Server**: Gunicorn
- **Web Server**: Nginx (recommended)
- **Containerization**: Docker
- **Image Processing**: Pillow

## API Endpoints Overview

### Users
- `POST /api/users/register/` - Register new user
- `GET /api/users/users/me/` - Get current user
- `PATCH /api/users/users/{id}/` - Update profile
- `POST /api/users/users/change_password/` - Change password

### Menu
- `GET /api/menu/categories/` - List categories
- `GET /api/menu/items/` - List menu items
- `GET /api/menu/items/seasonal/` - Get seasonal items
- `GET /api/menu/ingredients/` - List ingredients

### Reservations
- `POST /api/reservations/reservations/` - Create reservation
- `GET /api/reservations/reservations/` - List user reservations
- `GET /api/reservations/available-slots/` - Check availability
- `POST /api/reservations/reservations/{id}/cancel/` - Cancel reservation

### Restaurant
- `GET /api/restaurant/profile/` - Get restaurant info
- `POST /api/restaurant/inquiries/` - Submit inquiry
- `POST /api/restaurant/newsletter/subscribe/` - Subscribe
- `GET /api/restaurant/blog/` - Get blog posts
- `POST /api/restaurant/reviews/` - Submit review

## Getting Started

1. **Install**: `pip install -r requirements.txt`
2. **Configure**: Copy `.env.example` to `.env`
3. **Migrate**: `python manage.py migrate`
4. **Create Admin**: `python manage.py createsuperuser`
5. **Seed Data**: `python manage.py shell < scripts/seed_data.py`
6. **Run Server**: `python manage.py runserver`
7. **Access**: http://localhost:8000/admin and http://localhost:8000/api/

For detailed instructions, see **QUICK_START.md**

## Production Deployment

1. Update `.env` with production values
2. Set `DEBUG=False`
3. Configure PostgreSQL database
4. Run migrations
5. Collect static files: `python manage.py collectstatic`
6. Run with Gunicorn: `gunicorn curated_table_backend.wsgi:application`
7. Configure Nginx as reverse proxy
8. Set up SSL/HTTPS

For detailed deployment guide, see **SETUP_AND_DEPLOYMENT.md**

## Testing

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test menu

# Run with verbose output
python manage.py test -v 2
```

## Admin Panel Features

Access at: `http://localhost:8000/admin`

- User management and role assignment
- Menu category and item management
- Restaurant hours and time slot configuration
- Reservation management and status tracking
- Contact inquiry handling
- Newsletter subscriber management
- Blog post publishing
- Review moderation and featuring

## Security Features

✓ CORS protection  
✓ CSRF protection  
✓ SQL injection prevention  
✓ Password hashing  
✓ JWT token expiration  
✓ Role-based access control  
✓ Input validation  
✓ Secure headers  

## Recommended Frontend Integration

The backend is designed to work with:
- React frontend (Recommended)
- Vue.js frontend
- Mobile apps (iOS/Android)

Example frontend repository: `frontend/`

All frontend requests should include JWT token in Authorization header:
```
Authorization: Bearer {access_token}
```

---

**Status**: ✅ Production Ready  
**Version**: 1.0.0  
**Last Updated**: January 2024  

For complete documentation, refer to included markdown files.
