from src.models.section import Section
from src.extensions import db
from flask import Blueprint, request, jsonify

section_bp = Blueprint('section_bp', __name__, url_prefix='/sections')

@section_bp.route('/create-section', methods=['POST'])
def create_section():
    data = request.get_json()
    name = data.get('name')
    teacher_id = data.get('teacher_id')
    # student_id = data.get('student_id')

    if not all([name, teacher_id]):
        return jsonify({'message': 'Name and Teacher ID are required!'}), 400

    new_section = Section(
        name=name,
        teacher_id=teacher_id,
        # student_id=student_id
    )
    db.session.add(new_section)
    db.session.commit()

    return jsonify({'message': 'Section created successfully!'}), 201

@section_bp.route('/get-sections' , methods=['GET'])
def get_sections():
    sections = Section.query.all()
    section_list = []
    for section in sections:
        section_data = {
            'id' : section.id,
            'name' : section.name,
            'teacher_id' : section.teacher_id
        }

        section_list.append(section_data)

        return jsonify(section_list), 200
@section_bp.route('/update-section/<int:section_id>', methods=['PUT'])
def update_section(section_id):
    data = request.get_json()
    section = Section.query.get(section_id)
    if not section:
        return jsonify({'message' : 'Section not found!'})
    
    section.name = data.get('name', section.name)
    section.teacher_id = data.get('teacher_id', section.teacher_id)


    db.session.commit()
    return jsonify({'message' : 'Section updated successfully!'}), 200

@section_bp.route('/delete-section/<int:section_id>', methods=['DELETE'])
def delete_section(section_id):
    section = Section.query.get(section_id)
    if not section:
        return jsonify({'message' : 'Section not found!'}), 404
    
    db.session.delete(section)
    db.session.commit()
    return jsonify({'message' : 'Section deleted successfully!'}), 200

