from flask import Blueprint, request, jsonify
from app import db
from app.models import Survey, Question
from app.schemas import survey_schema, surveys_schema, question_schema, questions_schema
from sqlalchemy.exc import IntegrityError
import json

survey_bp = Blueprint('surveys', __name__)

@survey_bp.route('/', methods=['GET'])
def get_surveys():
    """Get all surveys with optional filtering"""
    try:
        user_name = request.args.get('user_name')
        survey_name = request.args.get('survey_name')
        version = request.args.get('version')
        
        query = Survey.query
        
        if user_name:
            query = query.filter(Survey.user_name.ilike(f'%{user_name}%'))
        if survey_name:
            query = query.filter(Survey.survey_name.ilike(f'%{survey_name}%'))
        if version:
            query = query.filter(Survey.version == version)
            
        surveys = query.order_by(Survey.created_at.desc()).all()
        return jsonify(surveys_schema.dump(surveys)), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@survey_bp.route('/<int:survey_id>', methods=['GET'])
def get_survey(survey_id):
    """Get a specific survey by ID"""
    try:
        survey = Survey.query.get_or_404(survey_id)
        return jsonify(survey_schema.dump(survey)), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@survey_bp.route('/', methods=['POST'])
def create_survey():
    """Create a new survey"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
            
        # Validate survey data
        survey_data = survey_schema.load(data)
        
        # Check if survey with same name and version exists for the user
        existing_survey = Survey.query.filter_by(
            user_name=survey_data.user_name,
            survey_name=survey_data.survey_name,
            version=survey_data.version
        ).first()
        
        if existing_survey:
            return jsonify({'error': 'Survey with this name and version already exists for this user'}), 409
        
        # Save survey
        db.session.add(survey_data)
        db.session.commit()
        
        return jsonify(survey_schema.dump(survey_data)), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@survey_bp.route('/<int:survey_id>', methods=['PUT'])
def update_survey(survey_id):
    """Update an existing survey"""
    try:
        survey = Survey.query.get_or_404(survey_id)
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Update survey fields
        if 'survey_name' in data:
            survey.survey_name = data['survey_name']
        if 'description' in data:
            survey.description = data['description']
        if 'is_active' in data:
            survey.is_active = data['is_active']
            
        db.session.commit()
        
        return jsonify(survey_schema.dump(survey)), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@survey_bp.route('/<int:survey_id>', methods=['DELETE'])
def delete_survey(survey_id):
    """Delete a survey"""
    try:
        survey = Survey.query.get_or_404(survey_id)
        db.session.delete(survey)
        db.session.commit()
        
        return jsonify({'message': 'Survey deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@survey_bp.route('/<int:survey_id>/questions', methods=['GET'])
def get_survey_questions(survey_id):
    """Get all questions for a specific survey"""
    try:
        survey = Survey.query.get_or_404(survey_id)
        questions = Question.query.filter_by(survey_id=survey_id).order_by(Question.order_index).all()
        
        return jsonify(questions_schema.dump(questions)), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
