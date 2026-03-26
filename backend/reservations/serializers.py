from rest_framework import serializers
from django.utils import timezone
from datetime import timedelta
from .models import Reservation, ReservationHistory, TimeSlot, RestaurantHours


class ReservationHistorySerializer(serializers.ModelSerializer):
    changed_by_name = serializers.CharField(source='changed_by.get_full_name', read_only=True)
    
    class Meta:
        model = ReservationHistory
        fields = ('id', 'status_from', 'status_to', 'changed_by_name', 'reason', 'created_at')


class ReservationListSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = Reservation
        fields = (
            'id', 'date', 'time', 'party_size', 'status', 
            'user_name', 'user_email', 'created_at'
        )


class ReservationDetailSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    user_phone = serializers.CharField(source='user.phone', read_only=True)
    history = ReservationHistorySerializer(many=True, read_only=True)
    
    class Meta:
        model = Reservation
        fields = (
            'id', 'user_name', 'user_email', 'user_phone', 'date', 'time',
            'party_size', 'status', 'special_requests', 'dietary_notes',
            'table_assigned', 'history', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'confirmation_token', 'created_at', 'updated_at')


class ReservationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ('date', 'time', 'party_size', 'special_requests', 'dietary_notes')
    
    def validate_date(self, value):
        if value < timezone.now().date():
            raise serializers.ValidationError("Reservation date must be in the future.")
        if value > timezone.now().date() + timedelta(days=90):
            raise serializers.ValidationError("Reservations can only be made up to 90 days in advance.")
        return value
    
    def validate_party_size(self, value):
        if value < 1 or value > 12:
            raise serializers.ValidationError("Party size must be between 1 and 12 guests.")
        return value


class TimeSlotSerializer(serializers.ModelSerializer):
    day_name = serializers.SerializerMethodField()
    
    class Meta:
        model = TimeSlot
        fields = ('id', 'day_of_week', 'day_name', 'start_time', 'end_time', 'max_capacity')
    
    def get_day_name(self, obj):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        return days[obj.day_of_week]


class RestaurantHoursSerializer(serializers.ModelSerializer):
    day_name = serializers.SerializerMethodField()
    
    class Meta:
        model = RestaurantHours
        fields = ('id', 'day_of_week', 'day_name', 'opening_time', 'closing_time', 'is_closed')
    
    def get_day_name(self, obj):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        return days[obj.day_of_week]
