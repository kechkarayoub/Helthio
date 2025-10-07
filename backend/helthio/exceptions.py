# pylint: disable=unnecessary-pass
"""
Custom exceptions for the helthio project.
"""


class HelthioBaseException(Exception):
    """Base exception for all helthio-related exceptions."""
    pass


class GeolocationException(HelthioBaseException):
    """Exception raised when geolocation services fail."""
    pass


class FileUploadException(HelthioBaseException):
    """Exception raised when file upload fails."""
    pass


class MessageSendException(HelthioBaseException):
    """Exception raised when message sending fails."""
    pass


class PhoneNumberException(HelthioBaseException):
    """Exception raised for phone number related issues."""
    pass


class EmailException(HelthioBaseException):
    """Exception raised for email related issues."""
    pass


class ValidationException(HelthioBaseException):
    """Exception raised for validation failures."""
    pass
