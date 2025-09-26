
from App.database import db

class Staff(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    staff_id = db.Column(db.String(20), nullable=False, unique=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    
    # Relationships
    hour_logs = db.relationship('HourLog', backref='staff', lazy=True)
    
    def __init__(self, staff_id, name, email, department):
        self.staff_id = staff_id
        self.name = name
        self.email = email
        self.department = department
    
    def get_json(self):
        return {
            'id': self.id,
            'staff_id': self.staff_id,
            'name': self.name,
            'email': self.email,
            'department': self.department
        }
    
    def __repr__(self):
        return f'<Staff {self.staff_id}: {self.name}>'
