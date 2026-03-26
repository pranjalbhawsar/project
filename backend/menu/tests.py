"""
Tests for menu application
"""

from django.test import TestCase
from menu.models import MenuCategory, MenuItem, MenuIngredient, PairingRecommendation


class MenuCategoryTestCase(TestCase):
    def setUp(self):
        self.category = MenuCategory.objects.create(
            name='Appetizers',
            description='Small plates',
            display_order=1,
            is_active=True
        )
    
    def test_category_creation(self):
        """Test menu category creation."""
        self.assertEqual(self.category.name, 'Appetizers')
        self.assertTrue(self.category.is_active)
    
    def test_category_string_representation(self):
        """Test category string representation."""
        self.assertEqual(str(self.category), 'Appetizers')


class MenuItemTestCase(TestCase):
    def setUp(self):
        self.category = MenuCategory.objects.create(
            name='Appetizers',
            description='Small plates'
        )
        
        self.item = MenuItem.objects.create(
            category=self.category,
            name='Beetroot Carpaccio',
            description='Salt-baked beetroots',
            price=18.00,
            is_vegetarian=True,
            is_available=True
        )
    
    def test_menu_item_creation(self):
        """Test menu item creation."""
        self.assertEqual(self.item.name, 'Beetroot Carpaccio')
        self.assertEqual(self.item.price, 18.00)
        self.assertTrue(self.item.is_vegetarian)
        self.assertTrue(self.item.is_available)
    
    def test_menu_item_string_representation(self):
        """Test item string representation."""
        self.assertEqual(str(self.item), 'Beetroot Carpaccio - $18.00')


class MenuIngredientTestCase(TestCase):
    def test_ingredient_creation(self):
        """Test ingredient creation."""
        ingredient = MenuIngredient.objects.create(
            name='Organic Beetroot',
            description='Local organic beetroots',
            source_region='California',
            is_organic=True
        )
        
        self.assertEqual(ingredient.name, 'Organic Beetroot')
        self.assertTrue(ingredient.is_organic)
