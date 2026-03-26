from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.utils import timezone
from django.db.models import Q, Sum
from datetime import datetime, timedelta
import secrets

from .models import Reservation, ReservationHistory, TimeSlot, RestaurantHours
from .serializers import (
    ReservationListSerializer,
    ReservationDetailSerializer,
    ReservationCreateSerializer,
    TimeSlotSerializer,
    RestaurantHoursSerializer,
)


class ReservationViewSet(viewsets.ModelViewSet):
    serializer_class = ReservationDetailSerializer
    permission_classes = (IsAuthenticated,)
    
    def get_queryset(self):
        """Users see only their reservations; staff sees all."""
        if self.request.user.role == 'staff' or self.request.user.is_staff:
            return Reservation.objects.all()
        return Reservation.objects.filter(user=self.request.user)
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ReservationListSerializer
        elif self.action == 'create':
            return ReservationCreateSerializer
        return ReservationDetailSerializer
    
    def create(self, request, *args, **kwargs):
        """Create a new reservation."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Generate confirmation token
        confirmation_token = secrets.token_urlsafe(32)
        
        reservation = Reservation.objects.create(
            user=request.user,
            confirmation_token=confirmation_token,
            status='pending',
            **serializer.validated_data
        )
        
        output_serializer = ReservationDetailSerializer(reservation)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)
    
    def perform_update(self, serializer):
        """Track status changes."""
        old_status = self.get_object().status
        instance = serializer.save()
        
        if old_status != instance.status:
            ReservationHistory.objects.create(
                reservation=instance,
                status_from=old_status,
                status_to=instance.status,
                changed_by=self.request.user
            )
    
    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        """Get user's upcoming reservations."""
        reservations = self.get_queryset().filter(
            date__gte=timezone.now().date(),
            status__in=['pending', 'confirmed']
        ).order_by('date', 'time')
        
        serializer = ReservationListSerializer(reservations, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def past(self, request):
        """Get user's past reservations."""
        reservations = self.get_queryset().filter(
            date__lt=timezone.now().date()
        ).order_by('-date', '-time')
        
        serializer = ReservationListSerializer(reservations, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel a reservation."""
        reservation = self.get_object()
        
        if reservation.status in ['completed', 'cancelled', 'no_show']:
            return Response(
                {'detail': f'Cannot cancel a {reservation.status} reservation.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        old_status = reservation.status
        reservation.status = 'cancelled'
        reservation.save()
        
        ReservationHistory.objects.create(
            reservation=reservation,
            status_from=old_status,
            status_to='cancelled',
            changed_by=request.user,
            reason=request.data.get('reason', '')
        )
        
        serializer = ReservationDetailSerializer(reservation)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[AllowAny])
    def confirm(self, request, pk=None):
        """Confirm reservation with token."""
        reservation = self.get_object()
        token = request.data.get('token')
        
        if token != reservation.confirmation_token:
            return Response(
                {'detail': 'Invalid confirmation token.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if reservation.status != 'pending':
            return Response(
                {'detail': 'Reservation is not pending.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        reservation.status = 'confirmed'
        reservation.save()
        
        serializer = ReservationDetailSerializer(reservation)
        return Response(serializer.data)


class AvailableSlotsView(generics.ListAPIView):
    """Get available reservation time slots."""
    
    serializer_class = TimeSlotSerializer
    permission_classes = (AllowAny,)
    
    def get_queryset(self):
        """Return active time slots."""
        return TimeSlot.objects.filter(is_active=True)
    
    def list(self, request, *args, **kwargs):
        """Override to include availability info."""
        date_str = request.query_params.get('date')
        party_size = request.query_params.get('party_size', 2)
        
        if not date_str:
            return Response(
                {'detail': 'date parameter is required (YYYY-MM-DD)'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            date = datetime.strptime(date_str, '%Y-%m-%d').date()
            party_size = int(party_size)
        except ValueError:
            return Response(
                {'detail': 'Invalid date format or party size'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get day of week
        day_of_week = date.weekday()
        
        # Get available slots for this day
        slots = TimeSlot.objects.filter(
            day_of_week=day_of_week,
            is_active=True
        )
        
        serializer = TimeSlotSerializer(slots, many=True)
        
        # Add availability information
        available_slots = []
        for slot_data in serializer.data:
            # Count existing reservations for this slot
            existing = Reservation.objects.filter(
                date=date,
                time=slot_data['start_time'],
                status__in=['confirmed', 'completed']
            ).aggregate(total_guests=Sum('party_size'))
            
            booked_guests = existing['total_guests'] or 0
            available_capacity = slot_data['max_capacity'] - booked_guests
            is_available = available_capacity >= party_size
            
            slot_data['available'] = is_available
            slot_data['available_capacity'] = available_capacity
            available_slots.append(slot_data)
        
        return Response(available_slots)


class TimeSlotViewSet(viewsets.ReadOnlyModelViewSet):
    """Time slot management."""
    
    queryset = TimeSlot.objects.filter(is_active=True)
    serializer_class = TimeSlotSerializer
    permission_classes = (AllowAny,)


class RestaurantHoursViewSet(viewsets.ReadOnlyModelViewSet):
    """Restaurant hours."""
    
    queryset = RestaurantHours.objects.all()
    serializer_class = RestaurantHoursSerializer
    permission_classes = (AllowAny,)
