"""
Form definitions with validation for the Car Detailing Studio application.
Uses Flask-WTF for form handling and validation.
"""

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, DateField, TimeField
from wtforms.validators import DataRequired, Email, Length, Regexp, ValidationError
from datetime import datetime, date, time
import re

class AppointmentForm(FlaskForm):
    """
    Form for creating and updating appointments.
    Includes comprehensive validation for all fields.
    """
    
    # Customer name field with length validation
    customer_name = StringField(
        'Customer Name',
        validators=[
            DataRequired(message='Customer name is required'),
            Length(min=2, max=100, message='Name must be between 2 and 100 characters')
        ]
    )
    
    # Email field with email format validation
    email = StringField(
        'Email Address',
        validators=[
            DataRequired(message='Email is required'),
            Email(message='Please enter a valid email address'),
            Length(max=120, message='Email must not exceed 120 characters')
        ]
    )
    
    # Phone field with pattern validation for various formats
    phone = StringField(
        'Phone Number',
        validators=[
            DataRequired(message='Phone number is required'),
            Regexp(
                r'^[\d\s\-\+\(\)]+$',
                message='Please enter a valid phone number (digits, spaces, +, -, () allowed)'
            ),
            Length(min=10, max=20, message='Phone number must be between 10 and 20 characters')
        ]
    )
    
    # Car model field
    car_model = StringField(
        'Car Make and Model',
        validators=[
            DataRequired(message='Car model is required'),
            Length(min=2, max=100, message='Car model must be between 2 and 100 characters')
        ]
    )
    
    # Service type dropdown
    service_type = SelectField(
        'Service Type',
        choices=[
            ('Basic Wash', 'Basic Wash'),
            ('Premium Wash', 'Premium Wash'),
            ('Interior Detailing', 'Interior Detailing'),
            ('Exterior Detailing', 'Exterior Detailing'),
            ('Full Detailing', 'Full Detailing'),
            ('Paint Protection', 'Paint Protection'),
            ('Ceramic Coating', 'Ceramic Coating')
        ],
        validators=[DataRequired(message='Please select a service type')]
    )
    
    # Appointment date field
    appointment_date = DateField(
        'Appointment Date',
        format='%Y-%m-%d',
        validators=[DataRequired(message='Appointment date is required')]
    )
    
    # Appointment time field
    appointment_time = TimeField(
        'Appointment Time',
        format='%H:%M',
        validators=[DataRequired(message='Appointment time is required')]
    )
    
    # Optional notes field
    notes = TextAreaField(
        'Additional Notes',
        validators=[Length(max=500, message='Notes must not exceed 500 characters')]
    )
    
    def validate_appointment_date(self, field):
        """
        Custom validator to ensure appointment date is not in the past.
        
        Args:
            field: The date field being validated
            
        Raises:
            ValidationError: If the date is in the past
        """
        if field.data < date.today():
            raise ValidationError('Appointment date cannot be in the past')
    
    def validate_appointment_time(self, field):
        """
        Custom validator to ensure appointment time is within business hours.
        Business hours: 8:00 AM to 6:00 PM
        
        Args:
            field: The time field being validated
            
        Raises:
            ValidationError: If the time is outside business hours
        """
        if field.data:
            hour = field.data.hour
            if hour < 8 or hour >= 18:
                raise ValidationError('Appointments must be between 8:00 AM and 6:00 PM')
    
    def validate_phone(self, field):
        """
        Additional custom validator for phone number.
        Ensures the phone contains at least 10 digits.
        
        Args:
            field: The phone field being validated
            
        Raises:
            ValidationError: If phone doesn't contain enough digits
        """
        # Remove all non-digit characters
        digits_only = re.sub(r'\D', '', field.data)
        if len(digits_only) < 10:
            raise ValidationError('Phone number must contain at least 10 digits')