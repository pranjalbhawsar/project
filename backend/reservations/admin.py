from django.contrib import admin
from .models import Reservation, ReservationHistory, TimeSlot, RestaurantHours


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'time', 'party_size', 'status', 'created_at')
    list_filter = ('status', 'date')
    search_fields = ('user__email', 'user__first_name', 'user__last_name')
    readonly_fields = ('confirmation_token', 'created_at', 'updated_at')
    date_hierarchy = 'date'


@admin.register(ReservationHistory)
class ReservationHistoryAdmin(admin.ModelAdmin):
    list_display = ('reservation', 'status_from', 'status_to', 'changed_by', 'created_at')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)


@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ('get_day_display', 'start_time', 'end_time', 'max_capacity', 'is_active')
    list_filter = ('is_active',)
    
    def get_day_display(self, obj):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        return days[obj.day_of_week]
    get_day_display.short_description = 'Day'


@admin.register(RestaurantHours)
class RestaurantHoursAdmin(admin.ModelAdmin):
    list_display = ('get_day_display', 'opening_time', 'closing_time', 'is_closed')
    
    def get_day_display(self, obj):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        return days[obj.day_of_week]
    get_day_display.short_description = 'Day'
