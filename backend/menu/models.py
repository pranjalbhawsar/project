from django.db import models


class MenuCategory(models.Model):
    """Menu categories (Appetizers, Main Courses, Desserts, Drinks)."""
    
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['display_order']
        verbose_name_plural = 'Menu Categories'
    
    def __str__(self):
        return self.name


class MenuItem(models.Model):
    """Individual menu items."""
    
    ALLERGEN_CHOICES = (
        ('nuts', 'Nuts'),
        ('dairy', 'Dairy'),
        ('gluten', 'Gluten'),
        ('shellfish', 'Shellfish'),
        ('eggs', 'Eggs'),
        ('soy', 'Soy'),
        ('sesame', 'Sesame'),
    )
    
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    
    image = models.ImageField(upload_to='menu_items/')
    image_alt_text = models.CharField(max_length=500, blank=True)
    
    is_vegetarian = models.BooleanField(default=False)
    is_vegan = models.BooleanField(default=False)
    allergens = models.CharField(
        max_length=100,
        blank=True,
        help_text="Comma-separated allergen codes"
    )
    
    is_available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'display_order']
        indexes = [
            models.Index(fields=['category', 'is_available']),
        ]
    
    def __str__(self):
        return f"{self.name} - ${self.price}"


class MenuIngredient(models.Model):
    """Track ingredients and their sourcing information."""
    
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    source_region = models.CharField(max_length=200, blank=True, help_text="Where sourced from")
    seasonal_availability = models.CharField(max_length=200, blank=True)
    is_organic = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class PairingRecommendation(models.Model):
    """Wine/beverage pairings for menu items."""
    
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name='pairings')
    beverage_name = models.CharField(max_length=200)
    beverage_type = models.CharField(max_length=100, help_text="Wine, Cocktail, etc.")
    description = models.TextField()
    pairing_notes = models.TextField(blank=True)
    
    class Meta:
        unique_together = ('menu_item', 'beverage_name')
    
    def __str__(self):
        return f"{self.menu_item.name} + {self.beverage_name}"
