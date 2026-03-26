# API Complete Documentation

## Dhurandhar Hotel - Django REST API

### Base URL
```
http://localhost:8000/api/
```

---

## Authentication

### Get JWT Token
```
POST /token/
Content-Type: application/json

{
    "username": "your_username",
    "password": "your_password"
}

Response:
{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Refresh Token
```
POST /token/refresh/
Content-Type: application/json

{
    "refresh": "your_refresh_token"
}
```

### Using Token in Requests
Add header to all authenticated requests:
```
Authorization: Bearer your_access_token
```

---

## Users Endpoints

### Register New User
```
POST /users/register/
Content-Type: application/json

{
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "password": "securepassword123",
    "password2": "securepassword123"
}
```

### Get Current User Profile
```
GET /users/users/me/
Authorization: Bearer token

Response:
{
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "+1-555-0123",
    "profile_image": "https://example.com/profile.jpg",
    "bio": "Food enthusiast",
    "dietary_restrictions": "Vegetarian",
    "is_newsletter_subscribed": true,
    "created_at": "2024-01-15T10:00:00Z"
}
```

### Update User Profile
```
PATCH /users/users/{user_id}/
Authorization: Bearer token
Content-Type: application/json

{
    "first_name": "John",
    "last_name": "Smith",
    "phone": "+1-555-0456",
    "bio": "Updated bio",
    "dietary_restrictions": "Vegan",
    "is_newsletter_subscribed": true
}
```

### Change Password
```
POST /users/users/change_password/
Authorization: Bearer token
Content-Type: application/json

{
    "old_password": "currentpassword",
    "new_password": "newpassword123"
}
```

### Subscribe/Unsubscribe Newsletter
```
POST /users/users/subscribe_newsletter/
Authorization: Bearer token

Response:
{
    "detail": "Newsletter subscribed.",
    "subscribed": true
}
```

---

## Menu Endpoints

### List Menu Categories
```
GET /menu/categories/
No authentication required

Response:
[
    {
        "id": 1,
        "name": "Appetizers",
        "description": "Small, vibrant plates",
        "items": [...]
    },
    {
        "id": 2,
        "name": "Main Courses",
        "description": "Masterpieces of culinary architecture",
        "items": [...]
    }
]
```

### Get Featured Items
```
GET /menu/categories/featured/
No authentication required

Response: Array of featured menu items
```

### List Menu Items
```
GET /menu/items/
No authentication required

Query Parameters:
- category={id} - Filter by category
- is_vegetarian=true - Show only vegetarian
- is_vegan=true - Show only vegan
- is_featured=true - Show only featured
- search={text} - Search by name/description
- ordering=price - Order by price
- page=1 - Pagination

Response:
{
    "count": 15,
    "next": "http://api.example.com/menu/items/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Heritage Beetroot Carpaccio",
            "description": "Salt-baked golden and candy beets...",
            "price": "18.00",
            "image": "https://example.com/image.jpg",
            "image_alt_text": "Beetroot dish",
            "is_vegetarian": true,
            "is_vegan": false,
            "allergens": "dairy",
            "allergens_list": ["dairy"],
            "is_available": true,
            "is_featured": false,
            "pairings": [
                {
                    "id": 1,
                    "beverage_name": "Sauvignon Blanc",
                    "beverage_type": "Wine",
                    "description": "Crisp white wine pairing",
                    "pairing_notes": "Complements the earthiness"
                }
            ],
            "created_at": "2024-01-15T10:00:00Z"
        }
    ]
}
```

### Get Seasonal Menu
```
GET /menu/items/seasonal/
No authentication required

Response: Array of seasonal items
```

### Get Menu Item Details
```
GET /menu/items/{id}/
No authentication required
```

### List Ingredients
```
GET /menu/ingredients/
No authentication required

Query Parameters:
- search={text} - Search by name
- ordering=name

Response: Array of ingredients with sourcing info
```

### Get Organic Ingredients
```
GET /menu/ingredients/organic/
No authentication required
```

---

## Reservations Endpoints

### Create Reservation
```
POST /reservations/reservations/
Authorization: Bearer token
Content-Type: application/json

{
    "date": "2024-04-15",
    "time": "19:00",
    "party_size": 4,
    "special_requests": "Window seating preferred",
    "dietary_notes": "One guest is vegetarian"
}

Response:
{
    "id": 1,
    "user_name": "John Doe",
    "user_email": "john@example.com",
    "user_phone": "+1-555-0123",
    "date": "2024-04-15",
    "time": "19:00:00",
    "party_size": 4,
    "status": "pending",
    "special_requests": "Window seating preferred",
    "dietary_notes": "One guest is vegetarian",
    "table_assigned": null,
    "history": [],
    "created_at": "2024-01-15T10:00:00Z",
    "updated_at": "2024-01-15T10:00:00Z"
}
```

### Get User Reservations
```
GET /reservations/reservations/
Authorization: Bearer token
```

### Get Upcoming Reservations
```
GET /reservations/reservations/upcoming/
Authorization: Bearer token

Response: Array of upcoming reservations
```

### Get Past Reservations
```
GET /reservations/reservations/past/
Authorization: Bearer token
```

### Get Reservation Details
```
GET /reservations/reservations/{id}/
Authorization: Bearer token
```

### Update Reservation
```
PATCH /reservations/reservations/{id}/
Authorization: Bearer token
Content-Type: application/json

{
    "special_requests": "Updated requests"
}
```

### Cancel Reservation
```
POST /reservations/reservations/{id}/cancel/
Authorization: Bearer token
Content-Type: application/json

{
    "reason": "Cannot attend"
}
```

### Confirm Reservation
```
POST /reservations/reservations/{id}/confirm/
Content-Type: application/json

{
    "token": "confirmation_token_from_email"
}
```

### Get Available Slots
```
GET /reservations/available-slots/?date=2024-04-15&party_size=4
No authentication required

Response:
[
    {
        "id": 1,
        "day_of_week": 2,
        "day_name": "Wednesday",
        "start_time": "18:00:00",
        "end_time": "19:00:00",
        "max_capacity": 12,
        "available": true,
        "available_capacity": 8
    }
]
```

### List Time Slots
```
GET /reservations/time-slots/
No authentication required
```

### Get Restaurant Hours
```
GET /reservations/hours/
No authentication required

Response:
[
    {
        "id": 1,
        "day_of_week": 0,
        "day_name": "Monday",
        "opening_time": "18:00:00",
        "closing_time": "22:00:00",
        "is_closed": false
    }
]
```

---

## Restaurant Endpoints

### Get Restaurant Profile
```
GET /restaurant/profile/
No authentication required

Response:
{
    "id": 1,
    "name": "Dhurandhar Hotel",
    "description": "A thoughtfully composed selection...",
    "address": "482 Verdant Avenue, San Francisco, CA",
    "phone": "+1 (415) 555-0128",
    "email": "hello@curatedtable.com",
    "latitude": 37.7749,
    "longitude": -122.4194,
    "founder_name": "Chef Name",
    "founder_bio": "Bio text",
    "logo": "https://example.com/logo.png",
    "featured_image": "https://example.com/main.jpg",
    "website": "https://curatedtable.com",
    "instagram": "curatedtable",
    "facebook": "curatedtable",
    "about_text": "Our story...",
    "mission_statement": "Small Gatherings, Grand Experiences",
    "established_year": 2024,
    "total_seats": 12
}
```

### Submit Contact Inquiry
```
POST /restaurant/inquiries/
No authentication required
Content-Type: application/json

{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-555-0123",
    "inquiry_type": "private_dining",
    "subject": "Private Event Inquiry",
    "message": "We'd like to book your space for 20 people..."
}

Response:
{
    "detail": "Thank you for your inquiry. We will respond shortly."
}
```

### Subscribe to Newsletter
```
POST /restaurant/newsletter/subscribe/
No authentication required
Content-Type: application/json

{
    "email": "subscriber@example.com",
    "first_name": "John"
}

Response:
{
    "detail": "Successfully subscribed to newsletter."
}
```

### Get Blog Posts
```
GET /restaurant/blog/
No authentication required

Query Parameters:
- search={text} - Search posts
- ordering=-published_at

Response: Array of published blog posts
```

### Get Blog Post Details
```
GET /restaurant/blog/{slug}/
No authentication required
```

### List Reviews
```
GET /restaurant/reviews/
No authentication required

Response: Array of approved reviews (paginated)
```

### Get Featured Reviews
```
GET /restaurant/reviews/featured/
No authentication required

Response: Array of featured reviews
```

### Submit Review
```
POST /restaurant/reviews/
No authentication required
Content-Type: application/json

{
    "name": "John Doe",
    "email": "john@example.com",
    "rating": 5,
    "review_text": "An extraordinary culinary experience!"
}

Response:
{
    "detail": "Thank you for your review. It will appear after moderation."
}
```

---

## Error Responses

### Validation Error
```
Status: 400 Bad Request

{
    "field_name": ["Error message"],
    "another_field": ["Error 1", "Error 2"]
}
```

### Authentication Error
```
Status: 401 Unauthorized

{
    "detail": "Authentication credentials were not provided."
}
```

### Permission Error
```
Status: 403 Forbidden

{
    "detail": "You do not have permission to perform this action."
}
```

### Not Found
```
Status: 404 Not Found

{
    "detail": "Not found."
}
```

### Server Error
```
Status: 500 Internal Server Error

{
    "detail": "Internal server error"
}
```

---

## Rate Limiting

Currently no rate limiting is implemented. Consider adding in production.

---

## CORS

CORS is enabled for:
- http://localhost:3000
- http://127.0.0.1:3000
- http://localhost:8000

Update `CORS_ALLOWED_ORIGINS` in settings for production.

---

## Pagination

Default page size: 10 items

Request:
```
GET /menu/items/?page=2
```

Response includes:
- `count`: Total items
- `next`: URL for next page
- `previous`: URL for previous page
- `results`: Array of items
