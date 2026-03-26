from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'created_at')
    list_filter = ('role', 'is_newsletter_subscribed', 'created_at')
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('phone', 'role', 'profile_image', 'bio', 'dietary_restrictions', 'is_newsletter_subscribed')}),
    )


admin.site.register(CustomUser, CustomUserAdmin)
