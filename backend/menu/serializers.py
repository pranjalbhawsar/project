from rest_framework import serializers
from .models import MenuCategory, MenuItem, MenuIngredient, PairingRecommendation


class PairingRecommendationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PairingRecommendation
        fields = ('id', 'beverage_name', 'beverage_type', 'description', 'pairing_notes')


class MenuItemSerializer(serializers.ModelSerializer):
    pairings = PairingRecommendationSerializer(many=True, read_only=True)
    allergens_list = serializers.SerializerMethodField()
    
    class Meta:
        model = MenuItem
        fields = (
            'id', 'name', 'description', 'price', 'image', 'image_alt_text',
            'is_vegetarian', 'is_vegan', 'allergens', 'allergens_list',
            'is_available', 'is_featured', 'pairings', 'created_at'
        )
    
    def get_allergens_list(self, obj):
        """Convert comma-separated allergens to list."""
        if obj.allergens:
            return [a.strip() for a in obj.allergens.split(',')]
        return []


class MenuCategorySerializer(serializers.ModelSerializer):
    items = MenuItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = MenuCategory
        fields = ('id', 'name', 'description', 'items')


class MenuIngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuIngredient
        fields = (
            'id', 'name', 'description', 'source_region',
            'seasonal_availability', 'is_organic'
        )
