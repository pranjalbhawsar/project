from django.contrib import admin
from .models import RestaurantProfile, ContactInquiry, NewsletterSubscription, BlogPost, Review


@admin.register(RestaurantProfile)
class RestaurantProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'established_year')
    fieldsets = (
        ('Basic Info', {'fields': ('name', 'description', 'established_year')}),
        ('Contact', {'fields': ('phone', 'email', 'address', 'website')}),
        ('Location', {'fields': ('latitude', 'longitude')}),
        ('Media', {'fields': ('logo', 'featured_image')}),
        ('Founder', {'fields': ('founder_name', 'founder_bio', 'founder_image')}),
        ('Social', {'fields': ('instagram', 'facebook')}),
        ('About', {'fields': ('about_text', 'mission_statement')}),
        ('Settings', {'fields': ('total_seats', 'is_active')}),
    )


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'inquiry_type', 'is_read', 'created_at')
    list_filter = ('inquiry_type', 'is_read', 'created_at')
    search_fields = ('name', 'email', 'subject')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(NewsletterSubscription)
class NewsletterSubscriptionAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'is_active', 'subscribed_at')
    list_filter = ('is_active', 'subscribed_at')
    search_fields = ('email',)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'is_published', 'published_at')
    list_filter = ('is_published', 'published_at')
    search_fields = ('title', 'author')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'is_approved', 'is_featured', 'created_at')
    list_filter = ('rating', 'is_approved', 'is_featured', 'created_at')
    search_fields = ('name', 'email')
