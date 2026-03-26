"""
Seed database with initial data for Dhurandhar Hotel
Run this after migrations: python manage.py shell < scripts/seed_data.py
"""

from django.utils import timezone
from datetime import time
from users.models import CustomUser
from restaurant.models import RestaurantProfile, NewsletterSubscription
from menu.models import MenuCategory, MenuItem, MenuIngredient
from reservations.models import TimeSlot, RestaurantHours

# Create restaurant profile
restaurant, created = RestaurantProfile.objects.get_or_create(
    name='Dhurandhar Hotel',
    defaults={
        'description': 'A thoughtfully composed selection of earth\'s finest offerings, curated for the discerning palate.',
        'address': '482 Verdant Avenue, Garden District, San Francisco, CA 94103',
        'phone': '+1 (415) 555-0128',
        'email': 'hello@curatedtable.com',
        'latitude': 37.7749,
        'longitude': -122.4194,
        'established_year': 2024,
        'total_seats': 12,
        'about_text': 'Founded on the belief that dining should be a ritual, not a transaction.',
        'mission_statement': 'Small Gatherings, Grand Experiences.',
    }
)
print(f"✓ Restaurant profile: {restaurant.name}")

# Create menu categories
categories_data = [
    ('Appetizers', 'Small, vibrant plates to awaken the senses'),
    ('Main Courses', 'Masterpieces of culinary architecture'),
    ('Desserts', 'Final act of the evening'),
    ('Drinks', 'Signature cocktails and curated wines'),
]

categories = {}
for name, description in categories_data:
    cat, _ = MenuCategory.objects.get_or_create(
        name=name,
        defaults={'description': description, 'display_order': len(categories)}
    )
    categories[name] = cat
    print(f"✓ Menu category: {name}")

# Create menu items
menu_items_data = [
    {
        'category': 'Appetizers',
        'name': 'Heritage Beetroot Carpaccio',
        'description': 'Salt-baked golden and candy beets, goat curd mousse, honeycomb, and wild sorrel.',
        'price': 18.00,
        'is_vegetarian': True,
    },
    {
        'category': 'Appetizers',
        'name': 'Scallop Crudo',
        'description': 'Hand-dived scallops, finger lime, pickled cucumber, and house-made chili oil.',
        'price': 24.00,
    },
    {
        'category': 'Main Courses',
        'name': 'Duo of Highland Lamb',
        'description': 'Slow-braised shoulder and pan-seared rack, served with pea purée, mint oil, and fondant potato.',
        'price': 52.00,
        'is_featured': True,
    },
    {
        'category': 'Main Courses',
        'name': 'Atlantic Cod in Cedar Shell',
        'description': 'Cedar-smoked cod loin, samphire, brown butter hollandaise, and crispy capers.',
        'price': 44.00,
    },
    {
        'category': 'Desserts',
        'name': 'Dark Chocolate Orb',
        'description': '70% Valrhona chocolate, salted caramel center, warm espresso ganache pour.',
        'price': 16.00,
        'is_vegetarian': True,
    },
    {
        'category': 'Desserts',
        'name': 'Honey & Lavender Mille-Feuille',
        'description': 'Caramelized puff pastry, lavender honey cream, and blackberry coulis.',
        'price': 14.00,
        'is_vegetarian': True,
    },
]

for item_data in menu_items_data:
    category = categories[item_data.pop('category')]
    item, _ = MenuItem.objects.get_or_create(
        name=item_data['name'],
        category=category,
        defaults=item_data
    )
    print(f"✓ Menu item: {item.name}")

# Create ingredients
ingredients_data = [
    ('Wild Rosemary', 'Fresh herbs from local farms', 'Northern California', True),
    ('Maldon Sea Salt', 'Premium sea salt from Essex', 'United Kingdom', True),
    ('Black Truffle', 'Winter black truffles', 'France', True),
    ('Heirloom Tomato', 'Heritage variety tomatoes', 'California', True),
]

for name, description, source, organic in ingredients_data:
    ing, _ = MenuIngredient.objects.get_or_create(
        name=name,
        defaults={
            'description': description,
            'source_region': source,
            'is_organic': organic,
        }
    )
    print(f"✓ Ingredient: {name}")

# Create restaurant hours
for day in range(7):
    RestaurantHours.objects.get_or_create(
        day_of_week=day,
        defaults={
            'opening_time': time(18, 0) if day < 5 else time(10, 0),  # Mon-Fri: 6pm, Sat-Sun: 10am
            'closing_time': time(22, 0) if day < 5 else time(23, 30),  # Mon-Fri: 10pm, Sat-Sun: 11:30pm
            'is_closed': False,
        }
    )
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
print(f"✓ Restaurant hours configured")

# Create time slots
slot_times = [(time(18, 0), time(19, 0)), (time(19, 30), time(20, 30)), (time(21, 0), time(22, 0))]
for day in range(5):  # Mon-Fri
    for start, end in slot_times:
        TimeSlot.objects.get_or_create(
            day_of_week=day,
            start_time=start,
            defaults={'end_time': end, 'max_capacity': 12}
        )

for day in range(5, 7):  # Sat-Sun
    slot_times_weekend = [(time(10, 0), time(11, 30)), (time(11, 30), time(13, 0)), (time(18, 0), time(19, 0)), (time(19, 30), time(20, 30))]
    for start, end in slot_times_weekend:
        TimeSlot.objects.get_or_create(
            day_of_week=day,
            start_time=start,
            defaults={'end_time': end, 'max_capacity': 12}
        )

print(f"✓ Time slots configured")

# Create newsletter subscriptions
newsletter_subscribers = [
    ('subscriber1@example.com', 'Emma'),
    ('subscriber2@example.com', 'James'),
]

for email, name in newsletter_subscribers:
    NewsletterSubscription.objects.get_or_create(
        email=email,
        defaults={'first_name': name}
    )
    print(f"✓ Newsletter subscriber: {email}")

print("\n✅ Database seeded successfully!")
