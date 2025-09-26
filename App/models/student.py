
from App.database import db

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(20), nullable=False, unique=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    total_hours = db.Column(db.Float, default=0.0)
    
    # Relationships
    hour_logs = db.relationship('HourLog', backref='student', lazy=True, cascade='all, delete-orphan')
    
    def __init__(self, student_id, name, email):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.total_hours = 0.0
    
    def get_json(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'name': self.name,
            'email': self.email,
            'total_hours': self.total_hours
        }
    
    def get_accolades(self):
        accolades = []
        if self.total_hours >= 10:
            accolades.append("Bronze Volunteer (10+ hours)")
        if self.total_hours >= 25:
            accolades.append("Silver Volunteer (25+ hours)")
        if self.total_hours >= 50:
            accolades.append("Gold Volunteer (50+ hours)")
        return accolades
    
    def __repr__(self):
        return f'<Student {self.student_id}: {self.name} - {self.total_hours} hours>'
