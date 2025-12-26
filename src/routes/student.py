from src.models.student import Student
from src.extensions import db
from flask import Blueprint, jsonify, request


student_bp = Blueprint('student_bp', __name__, url_prefix='/students')
@student_bp.route('/register-student', methods=['POST'])
def register_student():
    data = request.get_json()
    name = data.get('name')
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    section_id = data.get('section_id')

    if not all([name, username, email, password, section_id]):
        return jsonify({'message': 'All fields are required!'}), 400

    existing_student = Student.query.filter_by(username=username).first()
    if existing_student:
        return jsonify({'message': 'Username already exists!'}), 400

    new_student = Student(
        name=name,
        username=username,
        email=email,
        password=password,
        section_id=section_id
    )
    db.session.add(new_student)
    db.session.commit()

    return jsonify({'message': 'Student registered successfully!'}), 201

@student_bp.route('/get-students', methods=['GET'])
def get_students():
    students = Student.query.all()
    student_list =[]
    for student in students:
        student_data = {
            'id' : student.id,
            'name' : student.name,
            'username' : student.username,
            'email' : student.email,
            'section_id' : student.section_id
        }

        student_list.append(student_data)
        return jsonify(student_list), 200
@student_bp.route('/update-student/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    data = request.get_json()
    student = Student.query.get(student_id)
    if not student:
        return jsonify({'message' : 'Student not found!'})
    
    student.name = data.get('name', student.name)
    student.username = data.get('username', student.username)
    student.email = data.get('email', student.email)
    student.password = data.get('password', student.password)
    student.section_id = data.get('section_id', student.section_id)


    db.session.commit()
    return jsonify({'message' : 'Student updated successfully!'}), 200

@student_bp.route('/delete-student/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    student = student.query.get(student_id)
    if not student:
        return jsonify({'message' : 'Student not found!'}), 404
    
    db.session.delete(student)
    db.session.commit()

    return jsonify({'message' : 'Student deleted successfully!'}), 200
