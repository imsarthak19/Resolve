from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Ticket
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from functools import wraps

bp = Blueprint('main', __name__)

# RBAC Decorator
def role_required(required_roles):
    def wrapper(fn):
        @wraps(fn)
        @jwt_required()
        def decorator(*args, **kwargs):
            current_user_id = get_jwt_identity()
            user = User.query.get(current_user_id)
            if not user or user.role not in required_roles:
                return jsonify({"msg": "Access forbidden"}), 403
            return fn(*args, **kwargs)
        return decorator
    return wrapper

@bp.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data.get('email')).first()
    if user and user.check_password(data.get('password')):
        access_token = create_access_token(identity=user.id, additional_claims={"role": user.role})
        return jsonify(access_token=access_token, role=user.role, user=user.to_dict()), 200
    return jsonify({"msg": "Invalid credentials"}), 401

@bp.route('/admin/users', methods=['POST'])
@role_required(['Admin'])
def create_user():
    data = request.get_json()
    if User.query.filter_by(email=data.get('email')).first():
        return jsonify({"msg": "User already exists"}), 400
    
    user = User(email=data.get('email'), role=data.get('role'))
    user.set_password(data.get('password'))
    db.session.add(user)
    db.session.commit()
    return jsonify({"msg": "User created"}), 201

@bp.route('/tickets', methods=['POST'])
@role_required(['Executive'])
def create_ticket():
    current_user_id = get_jwt_identity()
    data = request.get_json()
    ticket = Ticket(executive_id=current_user_id, question=data.get('question'))
    db.session.add(ticket)
    db.session.commit()
    return jsonify(ticket.to_dict()), 201

@bp.route('/tickets', methods=['GET'])
@jwt_required()
def get_tickets():
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    
    if user.role == 'Admin':
        tickets = Ticket.query.all()
    elif user.role == 'Executive':
        tickets = Ticket.query.filter_by(executive_id=current_user_id).all()
    elif user.role == 'Manager1':
        tickets = Ticket.query.filter(
            (Ticket.manager1_id == current_user_id) | 
            (Ticket.status == 'Open') |
            (Ticket.status == 'Needs Revision')
        ).all()
    elif user.role == 'Manager2':
        tickets = Ticket.query.filter(
             (Ticket.status == 'Answered') | 
             (Ticket.manager2_id == current_user_id)
        ).all()
    else:
        tickets = []
        
    return jsonify([t.to_dict() for t in tickets]), 200

@bp.route('/tickets/<int:id>/answer', methods=['PUT'])
@role_required(['Manager1'])
def answer_ticket(id):
    current_user_id = get_jwt_identity()
    ticket = Ticket.query.get_or_404(id)
    data = request.get_json()
    
    ticket.answer = data.get('answer')
    ticket.manager1_id = current_user_id
    ticket.status = 'Answered'
    db.session.commit()
    return jsonify(ticket.to_dict()), 200

@bp.route('/tickets/<int:id>/review', methods=['PUT'])
@role_required(['Manager2'])
def review_ticket(id):
    current_user_id = get_jwt_identity()
    ticket = Ticket.query.get_or_404(id)
    data = request.get_json()
    
    status = data.get('review_status') # 'Approved' or 'Needs Revision'
    if status == 'Approved':
        ticket.status = 'Resolved'
        ticket.review_status = 'Approved'
    elif status == 'Needs Revision':
        ticket.status = 'Needs Revision'
        ticket.review_status = 'Needs Revision'
    
    ticket.manager2_id = current_user_id
    db.session.commit()
    return jsonify(ticket.to_dict()), 200

@bp.route('/users/me', methods=['GET'])
@jwt_required()
def get_me():
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return jsonify(user.to_dict()), 200
