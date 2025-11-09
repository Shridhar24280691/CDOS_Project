"""
Configuration file for the Car Detailing Studio application.
Contains all configuration settings including database, security, and deployment settings.
"""

import os

class Config:
    """
    Base configuration class containing all application settings.
    This class can be inherited for different environments (dev, prod, test).
    """
    
    # Secret key for session management and CSRF protection
    # In production, this should be set via environment variable
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Database configuration
    # Using SQLite for simplicity - file-based database
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///car_detailing.db'
    
    # Disable modification tracking to save resources
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Application settings
    APP_NAME = 'Car Detailing Studio'
    
    # Pagination settings
    APPOINTMENTS_PER_PAGE = 10
    
    # Date format for display
    DATE_FORMAT = '%Y-%m-%d'
    TIME_FORMAT = '%H:%M'
    
    # Business hours for validation
    BUSINESS_HOURS_START = 8  # 8 AM
    BUSINESS_HOURS_END = 18   # 6 PM
    
    # Service types available
    SERVICE_TYPES = [
        'Basic Wash',
        'Premium Wash',
        'Interior Detailing',
        'Exterior Detailing',
        'Full Detailing',
        'Paint Protection',
        'Ceramic Coating'
    ]
    
    # Deployment settings
    DEBUG = os.environ.get('FLASK_DEBUG') or False
    PORT = int(os.environ.get('PORT', 5000))
    HOST = os.environ.get('HOST', '0.0.0.0')