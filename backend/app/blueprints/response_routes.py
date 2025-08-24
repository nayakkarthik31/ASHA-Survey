from flask import Blueprint, request, jsonify
from app import db
from app.models import SurveyResponse, Answer, Survey
from app.schemas import response_schema, responses_schema
from sqlalchemy.exc import IntegrityError

response_bp = Blueprint('responses', __name__)

@response_bp.route('/', methods=['GET'])
def get_responses():
    """Get all survey responses with optional filtering"""
    try:
        survey_id = request.args.get('survey_id', type=int)
        respondent_name = request.args.get('respondent_name')
        
        query = SurveyResponse.query
        
        if survey_id:
            query = query.filter_by(survey_id=survey_id)
        if respondent_name:
            query = query.filter(SurveyResponse.respondent_name.ilike(f'%{respondent_name}%'))
            
        responses = query.order_by(SurveyResponse.submitted_at.desc()).all()
        return jsonify(responses_schema.dump(responses)), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@response_bp.route('/<int:response_id>', methods=['GET'])
def get_response(response_id):
    """Get a specific survey response by ID"""
    try:
        response = SurveyResponse.query.get_or_404(response_id)
        return jsonify(response_schema.dump(response)), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@response_bp.route('/', methods=['POST'])
def create_response():
    """Submit a new survey response"""
    print("=== CREATE_RESPONSE FUNCTION CALLED ===")
    try:
        data = request.get_json()
        print(f"Received data: {data}")
        
        if not data:
            print("No data provided")
            return jsonify({'error': 'No data provided'}), 400
            
        # Validate response data
        print("About to validate data with schema...")
        response_data = response_schema.load(data)
        print(f"Validated response_data: {response_data}")
        
        # Verify survey exists and is active
        print(f"Checking survey {response_data.survey_id}...")
        survey = Survey.query.get(response_data.survey_id)
        if not survey:
            print("Survey not found")
            return jsonify({'error': 'Survey not found'}), 404
            
        if not survey.is_active:
            print("Survey is not active")
            return jsonify({'error': 'Survey is not active'}), 400
        
        print("Survey validation passed, creating response...")
        
        # Create the response without answers first
        response = SurveyResponse(
            survey_id=response_data.survey_id,
            respondent_name=response_data.respondent_name,
            submitted_at=response_data.submitted_at
        )
        
        # Add the response to get an ID
        db.session.add(response)
        db.session.flush()  # This gets us the ID without committing
        print(f"Response created with ID: {response.id}")
        
        # Now add the answers with the correct response_id
        for answer_data in response_data.answers:
            print(f"Processing answer: {answer_data}")
            answer = Answer(
                question_id=answer_data.question_id,
                answer_text=answer_data.answer_text,
                response_id=response.id
            )
            db.session.add(answer)
        
        # Commit everything
        print("Committing to database...")
        db.session.commit()
        print("Database commit successful!")
        
        # Return the created response
        return jsonify(response_schema.dump(response)), 201
        
    except Exception as e:
        db.session.rollback()
        import traceback
        print(f"=== ERROR IN CREATE_RESPONSE ===")
        print(f"Error creating response: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        return jsonify({'error': str(e)}), 500

@response_bp.route('/<int:response_id>', methods=['PUT'])
def update_response(response_id):
    """Update an existing survey response"""
    try:
        response = SurveyResponse.query.get_or_404(response_id)
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Update response fields
        if 'respondent_name' in data:
            response.respondent_name = data['respondent_name']
            
        db.session.commit()
        
        return jsonify(response_schema.dump(response)), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@response_bp.route('/<int:response_id>', methods=['DELETE'])
def delete_response(response_id):
    """Delete a survey response"""
    try:
        response = SurveyResponse.query.get_or_404(response_id)
        db.session.delete(response)
        db.session.commit()
        
        return jsonify({'message': 'Response deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@response_bp.route('/survey/<int:survey_id>/summary', methods=['GET'])
def get_survey_summary(survey_id):
    """Get summary statistics for a survey"""
    print(f"=== GETTING SURVEY SUMMARY FOR SURVEY {survey_id} ===")
    try:
        survey = Survey.query.get_or_404(survey_id)
        print(f"Found survey: {survey.survey_name}")
        
        # Count total responses
        total_responses = SurveyResponse.query.filter_by(survey_id=survey_id).count()
        print(f"Total responses found: {total_responses}")
        
        # Get all responses for debugging
        all_responses = SurveyResponse.query.filter_by(survey_id=survey_id).all()
        print(f"All response IDs: {[r.id for r in all_responses]}")
        print(f"Response details: {[(r.id, r.submitted_at) for r in all_responses]}")
        
        # Get response count by date
        from sqlalchemy import func
        responses_by_date = db.session.query(
            func.date(SurveyResponse.submitted_at).label('date'),
            func.count(SurveyResponse.id).label('count')
        ).filter_by(survey_id=survey_id).group_by(
            func.date(SurveyResponse.submitted_at)
        ).order_by(func.date(SurveyResponse.submitted_at)).all()
        
        print(f"Responses by date: {responses_by_date}")
        
        summary = {
            'survey_id': survey_id,
            'survey_name': survey.survey_name,
            'total_responses': total_responses,
            'responses_by_date': [
                {'date': str(item.date), 'count': item.count}
                for item in responses_by_date
            ]
        }
        
        print(f"Final summary: {summary}")
        return jsonify(summary), 200
        
    except Exception as e:
        import traceback
        print(f"Error getting survey summary: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        return jsonify({'error': str(e)}), 500
