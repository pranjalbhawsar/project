"""
Quick start guide for Dhurandhar Hotel Django Backend
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'curated_table_backend.settings')
django.setup()

from users.models import CustomUser
from django.contrib.auth.models import Group, Permission

# Create user groups
staff_group, _ = Group.objects.get_or_create(name='Staff')
admin_group, _ = Group.objects.get_or_create(name='Admin')

print("✓ User groups created")

# Create admin user
admin_user, created = CustomUser.objects.get_or_create(
    username='admin',
    defaults={
        'email': 'admin@curatedtable.com',
        'first_name': 'Admin',
        'last_name': 'User',
        'is_staff': True,
        'is_superuser': True,
        'role': 'admin',
    }
)

if created:
    admin_user.set_password('admin123456')
    admin_user.save()
    print("✓ Admin user created (username: admin, password: admin123456)")
    print("  ⚠️  IMPORTANT: Change this password immediately in production!")
else:
    print("✓ Admin user already exists")

# Create test customer user
test_user, created = CustomUser.objects.get_or_create(
    username='testcustomer',
    defaults={
        'email': 'customer@example.com',
        'first_name': 'Test',
        'last_name': 'Customer',
        'role': 'customer',
        'is_newsletter_subscribed': True,
    }
)

if created:
    test_user.set_password('customer123')
    test_user.save()
    print("✓ Test customer created (username: testcustomer, password: customer123)")
else:
    print("✓ Test customer already exists")

print("\n✅ Initial setup complete!")
print("\nNext steps:")
print("1. Run migrations: python manage.py migrate")
print("2. Seed database: python manage.py shell < scripts/seed_data.py")
print("3. Start server: python manage.py runserver")
print("4. Visit admin: http://localhost:8000/admin")
