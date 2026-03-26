from django.contrib import admin
from .models import MenuCategory, MenuItem, MenuIngredient, PairingRecommendation


@admin.register(MenuCategory)
class MenuCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_order', 'is_active')
    list_filter = ('is_active',)
    ordering = ('display_order',)


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_vegetarian', 'is_available', 'is_featured')
    list_filter = ('category', 'is_vegetarian', 'is_vegan', 'is_available', 'is_featured')
    search_fields = ('name', 'description')
    ordering = ('category', 'display_order')


@admin.register(MenuIngredient)
class MenuIngredientAdmin(admin.ModelAdmin):
    list_display = ('name', 'source_region', 'is_organic')
    list_filter = ('is_organic', 'source_region')
    search_fields = ('name',)


@admin.register(PairingRecommendation)
class PairingRecommendationAdmin(admin.ModelAdmin):
    list_display = ('menu_item', 'beverage_name', 'beverage_type')
    list_filter = ('beverage_type',)
    search_fields = ('menu_item__name', 'beverage_name')
