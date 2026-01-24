from app import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), index=True, unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False) # 'Admin', 'Executive', 'Manager1', 'Manager2'

    def set_password(self, password):
        self.password_hash = generate_password_hash(password, method='pbkdf2:sha256')

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'role': self.role
        }

class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    executive_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question = db.Column(db.Text, nullable=False)
    
    manager1_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    answer = db.Column(db.Text, nullable=True)
    
    manager2_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    review_status = db.Column(db.String(20), default='Pending') # 'Pending', 'Approved', 'Needs Revision'
    
    status = db.Column(db.String(20), default='Open') # 'Open', 'Answered', 'Resolved', 'Needs Revision'
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    executive = db.relationship('User', foreign_keys=[executive_id], backref='raised_tickets')
    manager1 = db.relationship('User', foreign_keys=[manager1_id], backref='answered_tickets')
    manager2 = db.relationship('User', foreign_keys=[manager2_id], backref='reviewed_tickets')

    def to_dict(self):
        return {
            'id': self.id,
            'executive': self.executive.to_dict() if self.executive else None,
            'question': self.question,
            'answer': self.answer,
            'manager1': self.manager1.to_dict() if self.manager1 else None,
            'manager2': self.manager2.to_dict() if self.manager2 else None,
            'status': self.status,
            'review_status': self.review_status,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
