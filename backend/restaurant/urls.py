from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    RestaurantProfileViewSet,
    ContactInquiryViewSet,
    NewsletterSubscriptionView,
    BlogPostViewSet,
    ReviewViewSet,
)

router = DefaultRouter()
router.register(r'profile', RestaurantProfileViewSet, basename='profile')
router.register(r'inquiries', ContactInquiryViewSet, basename='inquiry')
router.register(r'blog', BlogPostViewSet, basename='blog-post')
router.register(r'reviews', ReviewViewSet, basename='review')

urlpatterns = [
    path('', include(router.urls)),
    path('newsletter/subscribe/', NewsletterSubscriptionView.as_view(), name='newsletter-subscribe'),
]
