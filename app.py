"""
Main Flask application for Car Detailing Studio.
Handles all routes, CRUD operations, and application logic.
"""

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from models import db, Appointment
from forms import AppointmentForm
from config import Config
from datetime import datetime

# Initialize Flask application
app = Flask(__name__)

# Load configuration from Config class
app.config.from_object(Config)

# Initialize database with app
db.init_app(app)

# Create database tables if they don't exist
with app.app_context():
    db.create_all()


@app.route('/')
def index():
    """
    Home page route - displays all appointments and booking form.
    
    Returns:
        Rendered HTML template with appointments list and form
    """
    # Create form instance for new appointments
    form = AppointmentForm()
    
    # Query all appointments ordered by date and time
    appointments = Appointment.query.order_by(
        Appointment.appointment_date.desc(),
        Appointment.appointment_time.desc()
    ).all()
    
    return render_template('index.html', form=form, appointments=appointments)


@app.route('/appointment/create', methods=['POST'])
def create_appointment():
    """
    CREATE operation - handles new appointment creation.
    Validates form data and saves to database.
    
    Returns:
        Redirect to home page with success/error message
    """
    form = AppointmentForm()
    
    # Validate form data
    if form.validate_on_submit():
        try:
            # Create new appointment instance
            new_appointment = Appointment(
                customer_name=form.customer_name.data,
                email=form.email.data,
                phone=form.phone.data,
                car_model=form.car_model.data,
                service_type=form.service_type.data,
                appointment_date=form.appointment_date.data,
                appointment_time=form.appointment_time.data,
                notes=form.notes.data
            )
            
            # Add to database session and commit
            db.session.add(new_appointment)
            db.session.commit()
            
            # Show success message
            flash('Appointment created successfully!', 'success')
            
        except Exception as e:
            # Rollback in case of error
            db.session.rollback()
            flash(f'Error creating appointment: {str(e)}', 'error')
    else:
        # Show validation errors
        for field, errors in form.errors.items():
            for error in errors:
                flash(f'{field}: {error}', 'error')
    
    return redirect(url_for('index'))


@app.route('/appointment/<int:appointment_id>')
def view_appointment(appointment_id):
    """
    READ operation - view single appointment details.
    
    Args:
        appointment_id: ID of the appointment to view
        
    Returns:
        JSON response with appointment data or 404 if not found
    """
    appointment = Appointment.query.get_or_404(appointment_id)
    return jsonify(appointment.to_dict())


@app.route('/appointment/<int:appointment_id>/edit', methods=['GET', 'POST'])
def edit_appointment(appointment_id):
    """
    UPDATE operation - edit existing appointment.
    
    Args:
        appointment_id: ID of the appointment to edit
        
    Returns:
        Rendered edit form (GET) or redirect to home (POST)
    """
    # Get appointment or return 404
    appointment = Appointment.query.get_or_404(appointment_id)
    
    # Create form and populate with existing data
    form = AppointmentForm(obj=appointment)
    
    if request.method == 'POST' and form.validate_on_submit():
        try:
            # Update appointment fields
            appointment.customer_name = form.customer_name.data
            appointment.email = form.email.data
            appointment.phone = form.phone.data
            appointment.car_model = form.car_model.data
            appointment.service_type = form.service_type.data
            appointment.appointment_date = form.appointment_date.data
            appointment.appointment_time = form.appointment_time.data
            appointment.notes = form.notes.data
            appointment.updated_at = datetime.utcnow()
            
            # Commit changes
            db.session.commit()
            flash('Appointment updated successfully!', 'success')
            return redirect(url_for('index'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating appointment: {str(e)}', 'error')
    
    # Get all appointments for the list
    appointments = Appointment.query.order_by(
        Appointment.appointment_date.desc(),
        Appointment.appointment_time.desc()
    ).all()
    
    return render_template('index.html', form=form, appointments=appointments, editing=appointment)


@app.route('/appointment/<int:appointment_id>/delete', methods=['POST'])
def delete_appointment(appointment_id):
    """
    DELETE operation - remove appointment from database.
    
    Args:
        appointment_id: ID of the appointment to delete
        
    Returns:
        Redirect to home page with success/error message
    """
    try:
        # Get appointment or return 404
        appointment = Appointment.query.get_or_404(appointment_id)
        
        # Delete from database
        db.session.delete(appointment)
        db.session.commit()
        
        flash('Appointment deleted successfully!', 'success')
        
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting appointment: {str(e)}', 'error')
    
    return redirect(url_for('index'))


@app.route('/health')
def health_check():
    """
    Health check endpoint for monitoring and deployment verification.
    
    Returns:
        JSON response with application status
    """
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'service': 'Car Detailing Studio'
    })


@app.errorhandler(404)
def not_found_error(error):
    """
    Handle 404 errors - page not found.
    
    Args:
        error: The error object
        
    Returns:
        Rendered error page with 404 status
    """
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """
    Handle 500 errors - internal server error.
    Rolls back database session in case of database errors.
    
    Args:
        error: The error object
        
    Returns:
        Rendered error page with 500 status
    """
    db.session.rollback()
    return render_template('500.html'), 500


if __name__ == '__main__':
    """
    Application entry point.
    Runs the Flask development server.
    """
    app.run(
        host="0.0.0.0",
        port=8080,
        debug=True  
    )