
from App.models import Staff, HourLog, Student
from App.database import db
from .student import get_student_by_id

def create_staff(staff_id, name, email, department):
    existing_staff = get_staff_by_id(staff_id)
    if existing_staff:
        return None
    
    new_staff = Staff(staff_id=staff_id, name=name, email=email, department=department)
    db.session.add(new_staff)
    db.session.commit()
    return new_staff

def get_staff_by_id(staff_id):
    result = db.session.execute(db.select(Staff).filter_by(staff_id=staff_id))
    return result.scalar_one_or_none()

def get_staff(id):
    return db.session.get(Staff, id)

def get_all_staff():
    return db.session.scalars(db.select(Staff)).all()

def get_all_staff_json():
    staff = get_all_staff()
    if not staff:
        return []
    return [s.get_json() for s in staff]

def log_student_hours(staff_id, student_id, hours, description):
    staff = get_staff_by_id(staff_id)
    student = get_student_by_id(student_id)
    
    if not staff or not student:
        return None
    
    hour_log = HourLog(
        student_id=student.id,
        staff_id=staff.id,
        hours=hours,
        description=description
    )
    
    db.session.add(hour_log)
    db.session.commit()
    return hour_log

def get_pending_confirmations(staff_id):
    staff = get_staff_by_id(staff_id)
    if not staff:
        return []
    
    return db.session.scalars(
        db.select(HourLog).filter_by(staff_id=staff.id, status='pending')
    ).all()
