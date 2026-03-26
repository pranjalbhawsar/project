from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ReservationViewSet,
    AvailableSlotsView,
    TimeSlotViewSet,
    RestaurantHoursViewSet,
)

router = DefaultRouter()
router.register(r'reservations', ReservationViewSet, basename='reservation')
router.register(r'time-slots', TimeSlotViewSet, basename='time-slot')
router.register(r'hours', RestaurantHoursViewSet, basename='restaurant-hours')

urlpatterns = [
    path('', include(router.urls)),
    path('available-slots/', AvailableSlotsView.as_view(), name='available-slots'),
]
