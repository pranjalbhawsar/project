# Quick Start Guide - Dhurandhar Hotel Backend

## Prerequisites

- Python 3.9+
- pip (Python package manager)
- PostgreSQL (optional, for production)
- Redis (optional, for Celery tasks)

## Installation & Setup

### Step 1: Clone & Navigate
```bash
cd backend
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment
```bash
# Copy example env file
cp .env.example .env

# Edit .env with your settings (optional for development)
# DEBUG=True is already set for development
```

### Step 5: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
# Follow prompts to create admin account
```

### Step 7: Load Sample Data (Optional)
```bash
# Option 1: Using seed script
python manage.py shell < scripts/seed_data.py

# Option 2: Using management command
python manage.py populate_db
```

### Step 8: Start Development Server
```bash
python manage.py runserver
```

Server will start at: `http://localhost:8000`

## Accessing the Application

### Admin Panel
```
URL: http://localhost:8000/admin
Username: (your superuser username)
Password: (your superuser password)
```

### API Root
```
URL: http://localhost:8000/api/
```

## Testing the API

### 1. Get Authentication Token
```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "your_username",
    "password": "your_password"
  }'
```

### 2. Register New User
```bash
curl -X POST http://localhost:8000/api/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "newuser",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "password": "securepass123",
    "password2": "securepass123"
  }'
```

### 3. Get Menu Items
```bash
curl http://localhost:8000/api/menu/items/
```

### 4. Create Reservation
```bash
curl -X POST http://localhost:8000/api/reservations/reservations/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "date": "2024-04-15",
    "time": "19:00",
    "party_size": 4,
    "special_requests": "Window seat"
  }'
```

### 5. Get Available Slots
```bash
curl 'http://localhost:8000/api/reservations/available-slots/?date=2024-04-15&party_size=4'
```

## Project Structure

```
backend/
├── curated_table_backend/      # Main Django project
│   ├── settings.py             # Settings and configuration
│   ├── urls.py                 # URL routing
│   ├── wsgi.py                 # WSGI application
│   └── __init__.py
│
├── users/                      # User authentication app
│   ├── models.py               # Custom user model
│   ├── views.py                # User viewsets
│   ├── serializers.py          # User serializers
│   ├── urls.py                 # User routes
│   ├── admin.py                # Admin configuration
│   └── migrations/
│
├── menu/                       # Menu management app
│   ├── models.py               # Menu models
│   ├── views.py                # Menu viewsets
│   ├── serializers.py          # Menu serializers
│   ├── admin.py                # Admin configuration
│   └── migrations/
│
├── reservations/               # Reservation system app
│   ├── models.py               # Reservation models
│   ├── views.py                # Reservation viewsets
│   ├── serializers.py          # Reservation serializers
│   ├── urls.py                 # Reservation routes
│   ├── admin.py                # Admin configuration
│   └── migrations/
│
├── restaurant/                 # Restaurant info app
│   ├── models.py               # Restaurant models
│   ├── views.py                # Restaurant viewsets
│   ├── serializers.py          # Restaurant serializers
│   ├── urls.py                 # Restaurant routes
│   ├── admin.py                # Admin configuration
│   ├── utils.py                # Email utilities
│   ├── management/             # Management commands
│   └── migrations/
│
├── scripts/                    # Utility scripts
│   ├── seed_data.py            # Database seeding
│   └── initial_setup.py        # Initial setup
│
├── manage.py                   # Django management
├── requirements.txt            # Python dependencies
├── .env.example               # Environment template
├── Dockerfile                 # Docker configuration
├── docker-compose.yml         # Docker compose
├── API_DOCUMENTATION.md       # API docs
├── QUICK_START.md            # This file
└── README.md                 # Project readme
```

## Database Models

### Users
- CustomUser (extends Django's User)
  - Custom fields: phone, role, profile_image, bio, dietary_restrictions, newsletter subscription

### Menu
- MenuCategory (Appetizers, Main Courses, Desserts, Drinks)
- MenuItem (Individual dishes with pricing, allergens, availability)
- MenuIngredient (Source tracking for ingredients)
- PairingRecommendation (Wine/beverage pairings)

### Reservations
- Reservation (Customer booking)
- ReservationHistory (Status change tracking)
- TimeSlot (Available time slots)
- RestaurantHours (Operating hours)

### Restaurant
- RestaurantProfile (Business information)
- ContactInquiry (Customer inquiries)
- NewsletterSubscription (Email subscribers)
- BlogPost (Editorial content)
- Review (Customer reviews)

## Common Commands

```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Run shell
python manage.py shell

# Collect static files
python manage.py collectstatic

# Run tests
python manage.py test

# Load data
python manage.py loaddata fixture_name

# Create fresh database
python manage.py flush
```

## Docker Setup (Optional)

### Using Docker Compose

```bash
# Build and start services
docker-compose up -d

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Run migrations
docker-compose exec web python manage.py migrate

# Seed database
docker-compose exec web python manage.py shell < scripts/seed_data.py

# Stop services
docker-compose down
```

Services started:
- Web: http://localhost:8000
- PostgreSQL: localhost:5432
- Redis: localhost:6379

## Production Setup

### Environment Variables
Update `.env` with production values:

```
SECRET_KEY=your-very-secure-random-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost:5432/database_name
CORS_ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Running with Gunicorn
```bash
gunicorn curated_table_backend.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

### Nginx Configuration
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location /static/ {
        alias /path/to/staticfiles/;
    }

    location /media/ {
        alias /path/to/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Troubleshooting

### Database Errors
```bash
# Reset database (development only)
python manage.py flush
python manage.py migrate
```

### Migration Issues
```bash
# Show migration status
python manage.py showmigrations

# Unapply migrations
python manage.py migrate app_name zero

# Remake migrations
python manage.py makemigrations
```

### Port Already in Use
```bash
# Run on different port
python manage.py runserver 8001
```

### Permission Issues
```bash
# Fix directory permissions
chmod -R 755 /path/to/backend
```

## Support

For detailed API documentation, see `API_DOCUMENTATION.md`
For project overview, see `README.md`

## Next Steps

1. **Customize Settings**: Update colors, hours, capacity in admin panel
2. **Add Menu Items**: Create your restaurant's menu via admin
3. **Configure Email**: Set up email backend for notifications
4. **Frontend Integration**: Connect with React frontend
5. **Deploy**: Move to production hosting
