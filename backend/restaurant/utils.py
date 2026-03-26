"""
Utility functions for the restaurant application
"""

from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string


def send_reservation_confirmation_email(reservation):
    """Send reservation confirmation email."""
    context = {
        'reservation': reservation,
        'confirmation_link': f"{settings.FRONTEND_URL}/confirm-reservation/{reservation.confirmation_token}/"
    }
    
    html_message = render_to_string('emails/reservation_confirmation.html', context)
    
    send_mail(
        subject='Reservation Confirmation - Dhurandhar Hotel',
        message='',
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[reservation.user.email],
        html_message=html_message,
    )


def send_inquiry_response_email(inquiry):
    """Send response to contact inquiry."""
    context = {'inquiry': inquiry}
    
    html_message = render_to_string('emails/inquiry_response.html', context)
    
    send_mail(
        subject='Response to Your Inquiry - Dhurandhar Hotel',
        message='',
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[inquiry.email],
        html_message=html_message,
    )


def send_welcome_email(user):
    """Send welcome email to new customer."""
    context = {'user': user}
    
    html_message = render_to_string('emails/welcome.html', context)
    
    send_mail(
        subject='Welcome to Dhurandhar Hotel',
        message='',
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[user.email],
        html_message=html_message,
    )
