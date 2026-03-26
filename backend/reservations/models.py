from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator

User = get_user_model()


class Reservation(models.Model):
    """Table reservations for the restaurant."""
    
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations')
    
    date = models.DateField()
    time = models.TimeField()
    party_size = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(12)],
        help_text="Number of guests (1-12)"
    )
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    special_requests = models.TextField(blank=True, null=True)
    dietary_notes = models.TextField(blank=True, null=True)
    
    table_assigned = models.CharField(max_length=50, blank=True, null=True)
    
    confirmation_token = models.CharField(max_length=100, unique=True, blank=True)
    reminder_sent = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date', '-time']
        indexes = [
            models.Index(fields=['user', 'date']),
            models.Index(fields=['status', 'date']),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=['date', 'time', 'table_assigned'],
                condition=models.Q(status__in=['confirmed', 'completed']),
                name='unique_table_time_slot'
            )
        ]
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.date} at {self.time} ({self.party_size} guests)"


class ReservationHistory(models.Model):
    """Track reservation status changes."""
    
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name='history')
    status_from = models.CharField(max_length=20)
    status_to = models.CharField(max_length=20)
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.reservation} - {self.status_from} → {self.status_to}"


class TimeSlot(models.Model):
    """Available dining time slots."""
    
    day_of_week = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(6)],
        help_text="0=Monday, 6=Sunday"
    )
    start_time = models.TimeField()
    end_time = models.TimeField()
    max_capacity = models.PositiveIntegerField(default=12)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        unique_together = ('day_of_week', 'start_time')
        ordering = ['day_of_week', 'start_time']
    
    def __str__(self):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        return f"{days[self.day_of_week]} {self.start_time}"


class RestaurantHours(models.Model):
    """Restaurant operating hours."""
    
    day_of_week = models.IntegerField(
        unique=True,
        validators=[MinValueValidator(0), MaxValueValidator(6)]
    )
    opening_time = models.TimeField(null=True, blank=True)
    closing_time = models.TimeField(null=True, blank=True)
    is_closed = models.BooleanField(default=False)
    
    class Meta:
        verbose_name_plural = 'Restaurant Hours'
    
    def __str__(self):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        if self.is_closed:
            return f"{days[self.day_of_week]} - CLOSED"
        return f"{days[self.day_of_week]} {self.opening_time} - {self.closing_time}"
