from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from django.utils import timezone

from .models import (
    RestaurantProfile, ContactInquiry, NewsletterSubscription,
    BlogPost, Review
)
from .serializers import (
    RestaurantProfileSerializer, ContactInquirySerializer,
    NewsletterSubscriptionSerializer, BlogPostSerializer, ReviewSerializer
)


class RestaurantProfileViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only restaurant profile."""
    queryset = RestaurantProfile.objects.filter(is_active=True)
    serializer_class = RestaurantProfileSerializer
    permission_classes = (AllowAny,)


class ContactInquiryViewSet(viewsets.ModelViewSet):
    """Create and manage contact inquiries."""
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    permission_classes = (AllowAny,) # Public can submit
    
    def create(self, request, *args, **kwargs):
        """Create new inquiry."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {'detail': 'Thank you for your inquiry. We will respond shortly.'},
            status=status.HTTP_201_CREATED
        )
    
    def get_queryset(self):
        """Only staff/admin can view inquiries."""
        if self.request.user.is_staff or self.request.user.role == 'staff':
            return ContactInquiry.objects.all()
        return ContactInquiry.objects.none()
    
    @action(detail=True, methods=['post'], permission_classes=[IsAdminUser])
    def mark_read(self, request, pk=None):
        """Mark inquiry as read."""
        inquiry = self.get_object()
        inquiry.is_read = True
        inquiry.save()
        return Response({'status': 'marked as read'})
    
    @action(detail=True, methods=['post'], permission_classes=[IsAdminUser])
    def respond(self, request, pk=None):
        """Respond to inquiry."""
        inquiry = self.get_object()
        response_text = request.data.get('response', '')
        
        if not response_text:
            return Response(
                {'detail': 'Response text is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        inquiry.response = response_text
        inquiry.responded_at = timezone.now()
        inquiry.save()
        
        # TODO: Send email to customer
        
        return Response({'status': 'response sent'})


class NewsletterSubscriptionView(generics.CreateAPIView):
    """Subscribe to newsletter."""
    queryset = NewsletterSubscription.objects.all()
    serializer_class = NewsletterSubscriptionSerializer
    permission_classes = (AllowAny,)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {'detail': 'Successfully subscribed to newsletter.'},
            status=status.HTTP_201_CREATED
        )


class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    """Blog posts (published only for public)."""
    serializer_class = BlogPostSerializer
    permission_classes = (AllowAny,)
    lookup_field = 'slug'
    
    def get_queryset(self):
        if self.request.user.is_staff:
            return BlogPost.objects.all()
        return BlogPost.objects.filter(is_published=True)


class ReviewViewSet(viewsets.ModelViewSet):
    """Customer reviews."""
    queryset = Review.objects.filter(is_approved=True)
    serializer_class = ReviewSerializer
    permission_classes = (AllowAny,) 
    
    def create(self, request, *args, **kwargs):
        """Submit review (requires moderation)."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {'detail': 'Thank you for your review. It will appear after moderation.'},
            status=status.HTTP_201_CREATED
        )
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured reviews."""
        reviews = Review.objects.filter(is_approved=True, is_featured=True)[:5]
        serializer = self.get_serializer(reviews, many=True)
        return Response(serializer.data)
