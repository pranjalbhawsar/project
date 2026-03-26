from rest_framework import serializers
from .models import RestaurantProfile, ContactInquiry, NewsletterSubscription, BlogPost, Review


class RestaurantProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = RestaurantProfile
        fields = (
            'id', 'name', 'description', 'address', 'phone', 'email',
            'latitude', 'longitude', 'founder_name', 'founder_bio',
            'logo', 'featured_image', 'website', 'instagram', 'facebook',
            'about_text', 'mission_statement', 'established_year', 'total_seats'
        )


class ContactInquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInquiry
        fields = ('name', 'email', 'phone', 'inquiry_type', 'subject', 'message')
    
    def create(self, validated_data):
        return ContactInquiry.objects.create(**validated_data)


class NewsletterSubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsletterSubscription
        fields = ('email', 'first_name')
    
    def create(self, validated_data):
        subscription, created = NewsletterSubscription.objects.get_or_create(
            email=validated_data['email'],
            defaults={'first_name': validated_data.get('first_name', '')}
        )
        if not created and not subscription.is_active:
            subscription.is_active = True
            subscription.save()
        return subscription


class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = (
            'id', 'title', 'slug', 'excerpt', 'content', 'featured_image',
            'author', 'category', 'published_at', 'created_at'
        )


class ReviewSerializer(serializers.ModelSerializer):
    rating_display = serializers.CharField(source='get_rating_display', read_only=True)
    
    class Meta:
        model = Review
        fields = ('id', 'name', 'rating', 'rating_display', 'review_text', 'created_at')
