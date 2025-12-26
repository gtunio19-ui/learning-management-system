from src.models.student_teacher import StudentTeacher
from src.extensions import db
from flask import Blueprint, request, jsonify


student_teacher_bp = Blueprint('student_teacher_bp', __name__)
@student_teacher_bp.route('/add-student-teacher', methods=['POST'])
def add_student_teacher():
    data = request.get_json()
    student_id = data.get('student_id')
    teacher_id = data.get('teacher_id')

    if not all([student_id, teacher_id]):
        return jsonify({'message' : 'Student ID and Teacher ID are rquired!'}), 400
    
    new_student_teacher = StudentTeacher(
        student_id = student_id,
        teacher_id = teacher_id
    )

    db.session.add(new_student_teacher)
    db.session.commit()

    return jsonify({'message' : 'Student-Teacher relationship added successfully!'}), 201


@student_teacher_bp.route('/get-student-teacher', methods=['GET'])
def get_student_teacher():
    students_teachers = StudentTeacher.query.all()

    student_teacher_list = []
    for student_teacher in students_teachers:
        student_teacher_data = {
            'id' : student_teacher.id,
            'student_id' : student_teacher.student_id,
            'teacher_id' : student_teacher.teacher_id
        }

        student_teacher_list.append(student_teacher_data)
        return jsonify(student_teacher_list), 201
    

@student_teacher_bp.route('/update-student-teacher/<int:student_teacher_id', methods=['PUT'])
def update_student_teacher(student_teacher_id):
    data = request.get_json()

    student_teacher = StudentTeacher.query.get(student_teacher_id)

    if not student_teacher:
        return jsonify({'message' : 'student and teacher is not found'}), 404
    
    student_teacher.student_id = data.get('student_id', student_teacher.student_id)
    student_teacher.teacher_id = data.get('teacher_id', student_teacher.teacher_id)

    db.session.commit()
    return jsonify({'message' : 'Student and teacher is updated successfully!'}), 201



