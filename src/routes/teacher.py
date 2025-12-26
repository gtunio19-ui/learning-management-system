from src.models.teacher import Teacher
from src.extensions import db
from flask import Blueprint, request, jsonify

teacher_bp = Blueprint('teacher_bp', __name__, url_prefix='/teachers')
@teacher_bp.route('/register-teacher', methods=['POST'])
def register_teacher():
    data = request.get_json()
    name = data.get('name')
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    subject = data.get('subject')
    section_name = data.get('section_name')

    if not all([name, username, email, password, subject, section_name]):
        return jsonify({'message': 'All fields are required!'}), 400

    existing_teacher = Teacher.query.filter_by(username=username).first()
    if existing_teacher:
        return jsonify({'message': 'Username already exists!'}), 400

    new_teacher = Teacher(
        name=name,
        username=username,
        email=email,
        password=password,
        subject=subject,
        section_name=section_name
    )
    db.session.add(new_teacher)
    db.session.commit()

    return jsonify({'message': 'Teacher registered successfully!'}), 201


@teacher_bp.route('/get-teachers', methods=['GET'])
def get_teachers():
    teachers = Teacher.query.all()
    teacher_list = []
    for teacher in teachers:
        teacher_data = {
            'id': teacher.id,
            'name': teacher.name,
            'username': teacher.username,
            'email': teacher.email,
            'subject': teacher.subject,
            'section_name': teacher.section_name
        }
        teacher_list.append(teacher_data)
        return jsonify(teacher_list), 200

@teacher_bp.route('/update-teacher/<int:teacher_id>', methods=['PUT'])
def update_teacher(teacher_id):
    data = request.get_json()
    teacher = Teacher.query.get(teacher_id)
    if not teacher:
        return jsonify({'message': 'Teacher not found!'}), 404

    teacher.name = data.get('name', teacher.name)
    teacher.username = data.get('username', teacher.username)
    teacher.email = data.get('email', teacher.email)
    teacher.password = data.get('password', teacher.password)
    teacher.subject = data.get('subject', teacher.subject)
    teacher.section_name = data.get('section_name', teacher.section_name)

    db.session.commit()
    return jsonify({'message': 'Teacher updated successfully!'}), 200

@teacher_bp.route('/delete-teacher/<int:teacher_id>', methods=['DELETE'])
def delete_teacher(teacher_id):
    teacher = Teacher.query.get(teacher_id)
    if not teacher:
        return jsonify({'message': 'Teacher not found!'}), 404

    db.session.delete(teacher)
    db.session.commit()
    return jsonify({'message': 'Teacher deleted successfully!'}), 200