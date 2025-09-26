from .user import create_user
from .student import create_student
from .staff import create_staff
from .hour_log import request_hour_confirmation, confirm_hours
from App.database import db


def initialize():
    db.drop_all()
    db.create_all()
    
    # Create default user
    create_user('bob', 'bobpass')
    
    # Create sample staff
    create_staff('ST001', 'Dr. Jane Smith', 'jane.smith@university.edu', 'Community Outreach')
    create_staff('ST002', 'Prof. John Davis', 'john.davis@university.edu', 'Student Affairs')
    
    # Create sample students
    create_student('STU001', 'Alice Johnson', 'alice.johnson@student.edu')
    create_student('STU002', 'Bob Wilson', 'bob.wilson@student.edu')
    create_student('STU003', 'Carol Brown', 'carol.brown@student.edu')
    
    # Create sample hour logs with some confirmed
    log1 = request_hour_confirmation('STU001', 'ST001', 15.0, 'Volunteered at local food bank')
    log2 = request_hour_confirmation('STU002', 'ST001', 8.0, 'Tutored elementary school students')
    log3 = request_hour_confirmation('STU001', 'ST002', 12.0, 'Organized campus cleanup event')
    log4 = request_hour_confirmation('STU003', 'ST001', 30.0, 'Led community garden project')
    
    # Confirm some hours to populate leaderboard
    if log1:
        confirm_hours(log1.id)
    if log3:
        confirm_hours(log3.id)
    if log4:
        confirm_hours(log4.id)
