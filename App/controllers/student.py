
from App.models import Student, HourLog
from App.database import db

def create_student(student_id, name, email):
    existing_student = get_student_by_id(student_id)
    if existing_student:
        return None
    
    new_student = Student(student_id=student_id, name=name, email=email)
    db.session.add(new_student)
    db.session.commit()
    return new_student

def get_student_by_id(student_id):
    result = db.session.execute(db.select(Student).filter_by(student_id=student_id))
    return result.scalar_one_or_none()

def get_student(id):
    return db.session.get(Student, id)

def get_all_students():
    return db.session.scalars(db.select(Student)).all()

def get_all_students_json():
    students = get_all_students()
    if not students:
        return []
    return [student.get_json() for student in students]

def get_student_leaderboard():
    students = db.session.scalars(db.select(Student).order_by(Student.total_hours.desc())).all()
    return students

def get_student_accolades(student_id):
    student = get_student_by_id(student_id)
    if not student:
        return None
    return student.get_accolades()

def get_student_hour_logs(student_id):
    student = get_student_by_id(student_id)
    if not student:
        return []
    return student.hour_logs
