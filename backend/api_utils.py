"""
API Response utilities
"""

from rest_framework.response import Response
from rest_framework import status


def get_success_response(data=None, message="Success", status_code=status.HTTP_200_OK):
    """Return a standardized success response."""
    return Response({
        'success': True,
        'message': message,
        'data': data
    }, status=status_code)


def get_error_response(error=None, message="Error", status_code=status.HTTP_400_BAD_REQUEST):
    """Return a standardized error response."""
    return Response({
        'success': False,
        'message': message,
        'error': error
    }, status=status_code)
