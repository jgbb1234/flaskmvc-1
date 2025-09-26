
from App.models import HourLog, Student, Staff
from App.database import db

def get_hour_log(id):
    return db.session.get(HourLog, id)

def get_all_hour_logs():
    return db.session.scalars(db.select(HourLog)).all()

def get_all_hour_logs_json():
    logs = get_all_hour_logs()
    if not logs:
        return []
    return [log.get_json() for log in logs]

def request_hour_confirmation(student_id, staff_id, hours, description):
    student = db.session.execute(db.select(Student).filter_by(student_id=student_id)).scalar_one_or_none()
    staff = db.session.execute(db.select(Staff).filter_by(staff_id=staff_id)).scalar_one_or_none()
    
    if not student or not staff:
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

def confirm_hours(log_id):
    hour_log = get_hour_log(log_id)
    if not hour_log:
        return False
    
    if hour_log.confirm():
        db.session.commit()
        return True
    return False

def reject_hours(log_id):
    hour_log = get_hour_log(log_id)
    if not hour_log:
        return False
    
    if hour_log.reject():
        db.session.commit()
        return True
    return False

def get_pending_requests():
    return db.session.scalars(db.select(HourLog).filter_by(status='pending')).all()

def get_confirmed_hours():
    return db.session.scalars(db.select(HourLog).filter_by(status='confirmed')).all()
