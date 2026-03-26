from django.db import models
from django.core.validators import URLValidator


class RestaurantProfile(models.Model):
    """Main restaurant information."""
    
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField()
    
    address = models.CharField(max_length=500)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    
    founder_name = models.CharField(max_length=200, blank=True)
    founder_bio = models.TextField(blank=True)
    founder_image = models.ImageField(upload_to='founders/', blank=True)
    
    logo = models.ImageField(upload_to='logos/')
    featured_image = models.ImageField(upload_to='restaurant/')
    
    website = models.URLField(blank=True)
    instagram = models.CharField(max_length=100, blank=True)
    facebook = models.CharField(max_length=100, blank=True)
    
    about_text = models.TextField(blank=True)
    mission_statement = models.TextField(blank=True)
    
    established_year = models.IntegerField(null=True, blank=True)
    total_seats = models.IntegerField(default=12)
    
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = 'Restaurant Profile'
    
    def __str__(self):
        return self.name


class ContactInquiry(models.Model):
    """Customer contact/inquiry submissions."""
    
    INQUIRY_TYPE_CHOICES = (
        ('general', 'General Inquiry'),
        ('private_dining', 'Private Dining'),
        ('press', 'Press & Media'),
        ('careers', 'Careers'),
        ('feedback', 'Feedback'),
    )
    
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    
    inquiry_type = models.CharField(max_length=50, choices=INQUIRY_TYPE_CHOICES)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    
    is_read = models.BooleanField(default=False)
    response = models.TextField(blank=True, null=True)
    responded_at = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.inquiry_type}"


class NewsletterSubscription(models.Model):
    """Email newsletter subscriptions."""
    
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    unsubscribed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-subscribed_at']
    
    def __str__(self):
        return self.email


class BlogPost(models.Model):
    """Blog/editorial content."""
    
    title = models.CharField(max_length=500)
    slug = models.SlugField(unique=True)
    excerpt = models.CharField(max_length=500)
    content = models.TextField()
    
    featured_image = models.ImageField(upload_to='blog/')
    
    author = models.CharField(max_length=200)
    category = models.CharField(max_length=100, blank=True)
    
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-published_at', '-created_at']
    
    def __str__(self):
        return self.title


class Review(models.Model):
    """Customer reviews/ratings."""
    
    RATING_CHOICES = (
        (1, '⭐'),
        (2, '⭐⭐'),
        (3, '⭐⭐⭐'),
        (4, '⭐⭐⭐⭐'),
        (5, '⭐⭐⭐⭐⭐'),
    )
    
    name = models.CharField(max_length=200)
    email = models.EmailField()
    rating = models.IntegerField(choices=RATING_CHOICES)
    review_text = models.TextField()
    
    is_approved = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.get_rating_display()}"
