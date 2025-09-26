
from App.database import db
from datetime import datetime

class HourLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    hours = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text, nullable=False)
    date_logged = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='pending')  # pending, confirmed, rejected
    
    def __init__(self, student_id, staff_id, hours, description):
        self.student_id = student_id
        self.staff_id = staff_id
        self.hours = hours
        self.description = description
        self.status = 'pending'
    
    def get_json(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'staff_id': self.staff_id,
            'hours': self.hours,
            'description': self.description,
            'date_logged': self.date_logged.isoformat() if self.date_logged else None,
            'status': self.status,
            'student_name': self.student.name if self.student else None,
            'staff_name': self.staff.name if self.staff else None
        }
    
    def confirm(self):
        if self.status == 'pending':
            self.status = 'confirmed'
            # Update student's total hours
            self.student.total_hours += self.hours
            return True
        return False
    
    def reject(self):
        if self.status == 'pending':
            self.status = 'rejected'
            return True
        return False
    
    def __repr__(self):
        return f'<HourLog {self.id}: {self.hours} hours - {self.status}>'
