"""
Management command to generate sample data for testing
Run: python manage.py populate_db
"""

from django.core.management.base import BaseCommand
from users.models import CustomUser
from restaurant.models import RestaurantProfile, Review
from menu.models import MenuCategory, MenuItem, MenuIngredient
from reservations.models import Reservation, TimeSlot, RestaurantHours
from datetime import datetime, timedelta, time
from django.utils import timezone


class Command(BaseCommand):
    help = "Populates database with sample data"
    
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Starting database population..."))
        
        # Create test users
        for i in range(5):
            CustomUser.objects.get_or_create(
                username=f'user{i}',
                defaults={
                    'email': f'user{i}@example.com',
                    'first_name': f'User{i}',
                    'last_name': 'Test',
                    'password': 'password123',
                }
            )
        
        self.stdout.write(self.style.SUCCESS("✓ Sample users created"))
        
        # Create sample reviews
        if RestaurantProfile.objects.exists():
            for i in range(3):
                Review.objects.get_or_create(
                    email=f'reviewer{i}@example.com',
                    defaults={
                        'name': f'Reviewer {i}',
                        'rating': 5,
                        'review_text': 'An extraordinary culinary experience!',
                        'is_approved': True,
                        'is_featured': True,
                    }
                )
        
        self.stdout.write(self.style.SUCCESS("✓ Sample reviews created"))
        self.stdout.write(self.style.SUCCESS("Database population completed!"))
