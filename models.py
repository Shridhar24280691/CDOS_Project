"""
Database models for the Car Detailing Studio application.
Defines the structure of data stored in the database.
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Initialize SQLAlchemy instance
# This will be configured in app.py
db = SQLAlchemy()

class Appointment(db.Model):
    """
    Appointment model representing a car detailing booking.
    
    Attributes:
        id: Unique identifier for each appointment (primary key)
        customer_name: Name of the customer booking the service
        email: Customer's email address for confirmation
        phone: Customer's contact phone number
        car_model: Make and model of the car to be detailed
        service_type: Type of detailing service requested
        appointment_date: Date of the scheduled appointment
        appointment_time: Time of the scheduled appointment
        notes: Additional notes or special requests
        created_at: Timestamp when the appointment was created
        updated_at: Timestamp when the appointment was last updated
    """
    
    # Table name in database
    __tablename__ = 'appointments'
    
    # Primary key - auto-incrementing integer
    id = db.Column(db.Integer, primary_key=True)
    
    # Customer information fields
    customer_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    
    # Car and service information
    car_model = db.Column(db.String(100), nullable=False)
    service_type = db.Column(db.String(50), nullable=False)
    
    # Appointment scheduling
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_time = db.Column(db.Time, nullable=False)
    
    # Additional information
    notes = db.Column(db.Text, nullable=True)
    
    # Timestamps for tracking
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        """
        String representation of the Appointment object.
        Useful for debugging and logging.
        """
        return f'<Appointment {self.id}: {self.customer_name} - {self.service_type}>'
    
    def to_dict(self):
        """
        Convert appointment object to dictionary format.
        Useful for JSON responses and API endpoints.
        
        Returns:
            dict: Dictionary representation of the appointment
        """
        return {
            'id': self.id,
            'customer_name': self.customer_name,
            'email': self.email,
            'phone': self.phone,
            'car_model': self.car_model,
            'service_type': self.service_type,
            'appointment_date': self.appointment_date.strftime('%Y-%m-%d'),
            'appointment_time': self.appointment_time.strftime('%H:%M'),
            'notes': self.notes,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S')
        }