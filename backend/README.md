# Dhurandhar Hotel - Django Backend

A production-ready Django REST Framework backend for "Dhurandhar Hotel" high-end restaurant website.

## Features

### Authentication & Users
- Custom user model with roles (customer, staff, admin)
- JWT-based authentication (SimpleJWT)
- User registration and profile management
- Password management and newsletter subscription

### Menu Management
- Dynamic menu categories and items
- Pricing and availability tracking
- Dietary restriction support (vegetarian, vegan)
- Allergen information tracking
- Wine/beverage pairing recommendations
- Ingredient sourcing information

### Reservations
- Reservation booking system with availability
- Time slot management
- Restaurant hours configuration
- Reservation history tracking
- Confirmation tokens
- Status management (pending, confirmed, completed, cancelled)

### Restaurant Info
- Restaurant profile and location
- Contact inquiry system
- Newsletter subscriptions
- Blog/editorial content management
- Customer reviews and ratings

## Project Structure

```
backend/
├── curated_table_backend/   # Main project config
├── users/                   # User management app
├── menu/                    # Menu management app
├── reservations/            # Reservation system app
├── restaurant/              # Restaurant info app
├── manage.py
├── requirements.txt
└── .env.example
```

## Installation

### 1. Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Setup

```bash
cp .env.example .env
# Edit .env with your settings
```

### 4. Database Setup

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Load Sample Data (Optional)

```bash
python manage.py shell
```

Then run the initialization script in `scripts/seed_data.py`

## Running the Server

```bash
python manage.py runserver
```

Server runs on `http://localhost:8000`
Admin panel: `http://localhost:8000/admin`

## API Endpoints

### Authentication
```
POST   /api/token/                     # Get JWT token
POST   /api/token/refresh/             # Refresh token
```

### Users
```
POST   /api/users/register/             # Register new user
GET    /api/users/users/               # List users (admin)
GET    /api/users/users/me/            # Get current user
PATCH  /api/users/users/{id}/          # Update user
POST   /api/users/users/change_password/  # Change password
POST   /api/users/users/subscribe_newsletter/  # Subscribe
```

### Menu
```
GET    /api/menu/categories/           # List menu categories
GET    /api/menu/items/                # List menu items
GET    /api/menu/items/{id}/           # Get menu item details
GET    /api/menu/items/seasonal/       # Get seasonal menu
GET    /api/menu/ingredients/          # List ingredients
```

### Reservations
```
POST   /api/reservations/reservations/  # Create reservation
GET    /api/reservations/reservations/  # List user reservations
GET    /api/reservations/reservations/upcoming/  # Upcoming reservations
POST   /api/reservations/reservations/{id}/cancel/  # Cancel reservation
GET    /api/reservations/available-slots/  # Get available slots
GET    /api/reservations/time-slots/   # List time slots
GET    /api/reservations/hours/        # Get restaurant hours
```

### Restaurant
```
GET    /api/restaurant/profile/        # Get restaurant info
POST   /api/restaurant/inquiries/      # Submit contact inquiry
POST   /api/restaurant/newsletter/subscribe/  # Subscribe newsletter
GET    /api/restaurant/blog/           # Get blog posts
POST   /api/restaurant/reviews/        # Submit review
GET    /api/restaurant/reviews/featured/  # Get featured reviews
```

## Admin Panel Features

### Users
- Manage customer profiles
- View user roles and permissions
- Track newsletter subscriptions

### Menu Management
- Create/edit menu categories
- Add menu items with pricing
- Manage ingredient sourcing
- Configure beverage pairings

### Reservations
- View all reservations
- Change reservation status
- Assign tables
- Track reservation history

### Restaurant Settings
- Update restaurant profile
- Manage contact inquiries
- Configure hours of operation
- Publish blog posts
- Approve customer reviews

## API Documentation

Full API documentation available at:
- Swagger UI: `http://localhost:8000/schema/swagger/`
- ReDoc: `http://localhost:8000/schema/redoc/`

## Settings

Key settings in `curated_table_backend/settings.py`:

- **DEBUG**: Set to `False` in production
- **ALLOWED_HOSTS**: Add your domain
- **DATABASES**: Configure database connection
- **CORS_ALLOWED_ORIGINS**: Add frontend URL
- **EMAIL_BACKEND**: Configure email service
- **REST_FRAMEWORK**: API settings

## Deployment

### Using Gunicorn

```bash
gunicorn curated_table_backend.wsgi:application --bind 0.0.0.0:8000
```

### Using Docker

```bash
docker build -t curated-table-backend .
docker run -p 8000:8000 curated-table-backend
```

### Production Checklist

- [ ] Set `DEBUG=False`
- [ ] Update `SECRET_KEY` with strong random value
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up PostgreSQL for production
- [ ] Configure email backend (SendGrid, Mailgun, etc.)
- [ ] Enable HTTPS/SSL
- [ ] Set up static file serving (WhiteNoise, CloudFront, etc.)
- [ ] Configure CORS for frontend domain
- [ ] Set up logging and monitoring
- [ ] Configure backup strategy

## Development Tools

### Create Initial Data

```bash
python manage.py shell < scripts/seed_data.py
```

### Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Run Tests

```bash
python manage.py test
```

### Code Formatting

```bash
black .
isort .
```

## Common Tasks

### Add Menu Item

Use the admin panel or API:
```bash
POST /api/menu/items/
{
    "name": "Heritage Beetroot Carpaccio",
    "category": 1,
    "description": "Salt-baked golden and candy beets...",
    "price": "18.00",
    "is_vegetarian": true
}
```

### Create Reservation

```bash
POST /api/reservations/reservations/
{
    "date": "2024-04-15",
    "time": "19:00",
    "party_size": 4,
    "special_requests": "Window seating preferred"
}
```

### Submit Contact Inquiry

```bash
POST /api/restaurant/inquiries/
{
    "name": "John Doe",
    "email": "john@example.com",
    "inquiry_type": "private_dining",
    "subject": "Private Event Inquiry",
    "message": "We'd like to book your space..."
}
```

## Error Handling

The API returns consistent error responses:

```json
{
    "detail": "Error message",
    "errors": {
        "field_name": ["Error for this field"]
    }
}
```

HTTP Status Codes:
- `200`: OK
- `201`: Created
- `400`: Bad Request
- `401`: Unauthorized
- `403`: Forbidden
- `404`: Not Found
- `500`: Server Error

## Team & Support

For issues and questions, please refer to the frontend team or submit an issue on the project repository.

## License

This project is proprietary and confidential.
