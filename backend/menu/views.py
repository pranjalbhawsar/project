from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import MenuCategory, MenuItem, MenuIngredient
from .serializers import (
    MenuCategorySerializer,
    MenuItemSerializer,
    MenuIngredientSerializer,
)


class MenuCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MenuCategory.objects.filter(is_active=True)
    serializer_class = MenuCategorySerializer
    permission_classes = (AllowAny,)
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get all featured items across categories."""
        items = MenuItem.objects.filter(is_featured=True, is_available=True)
        serializer = MenuItemSerializer(items, many=True)
        return Response(serializer.data)


class MenuItemViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MenuItem.objects.filter(is_available=True)
    serializer_class = MenuItemSerializer
    permission_classes = (AllowAny,)
    
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filterset_fields = ('category', 'is_vegetarian', 'is_vegan', 'is_featured')
    search_fields = ('name', 'description')
    ordering_fields = ('price', 'name', 'created_at')
    ordering = ('category__display_order', 'display_order')
    
    @action(detail=False, methods=['get'])
    def seasonal(self, request):
        """Get current seasonal menu items."""
        items = MenuItem.objects.filter(
            is_available=True,
            is_featured=True
        )[:6]
        serializer = self.get_serializer(items, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def pairings(self, request, pk=None):
        """Get beverage pairings for specific menu item."""
        menu_item = self.get_object()
        pairings = menu_item.pairings.all()
        serializer = MenuItemSerializer(menu_item)
        return Response(serializer.data)


class MenuIngredientViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MenuIngredient.objects.all()
    serializer_class = MenuIngredientSerializer
    permission_classes = (AllowAny,)
    
    filter_backends = (SearchFilter, OrderingFilter)
    search_fields = ('name', 'source_region')
    ordering_fields = ('name', 'source_region')
    
    @action(detail=False, methods=['get'])
    def organic(self, request):
        """Get all organic ingredients."""
        ingredients = MenuIngredient.objects.filter(is_organic=True)
        serializer = self.get_serializer(ingredients, many=True)
        return Response(serializer.data)
