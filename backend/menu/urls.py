from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MenuCategoryViewSet, MenuItemViewSet, MenuIngredientViewSet

router = DefaultRouter()
router.register(r'categories', MenuCategoryViewSet, basename='category')
router.register(r'items', MenuItemViewSet, basename='menu-item')
router.register(r'ingredients', MenuIngredientViewSet, basename='ingredient')

urlpatterns = [
    path('', include(router.urls)),
]
