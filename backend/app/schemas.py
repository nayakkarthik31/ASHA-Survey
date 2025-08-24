from marshmallow import Schema, fields, validate, post_load
from app.models import Survey, Question, SurveyResponse, Answer

class QuestionSchema(Schema):
    id = fields.Int(dump_only=True)
    question_text = fields.Str(required=True, validate=validate.Length(min=1, max=1000))
    question_type = fields.Str(required=True, validate=validate.OneOf(['multiple_choice', 'text']))
    order_index = fields.Int(required=True, validate=validate.Range(min=1))
    is_required = fields.Bool(missing=True)
    options = fields.List(fields.Str(), allow_none=True)
    
    @post_load
    def make_question(self, data, **kwargs):
        return Question(**data)

class SurveySchema(Schema):
    id = fields.Int(dump_only=True)
    user_name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    survey_name = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    version = fields.Str(missing='1.0', validate=validate.Length(max=50))
    description = fields.Str(allow_none=True)
    is_active = fields.Bool(missing=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
    questions = fields.Nested(QuestionSchema, many=True, required=True)
    
    @post_load
    def make_survey(self, data, **kwargs):
        return Survey(**data)

class AnswerSchema(Schema):
    id = fields.Int(dump_only=True)
    question_id = fields.Int(required=True)
    answer_text = fields.Str(required=True, validate=validate.Length(min=1, max=1000))
    
    @post_load
    def make_answer(self, data, **kwargs):
        return Answer(**data)

class SurveyResponseSchema(Schema):
    id = fields.Int(dump_only=True)
    survey_id = fields.Int(required=True)
    respondent_name = fields.Str(allow_none=True, validate=validate.Length(max=100))
    submitted_at = fields.DateTime(dump_only=True)
    answers = fields.Nested(AnswerSchema, many=True, required=True)
    
    @post_load
    def make_response(self, data, **kwargs):
        return SurveyResponse(**data)

# Schema instances
question_schema = QuestionSchema()
questions_schema = QuestionSchema(many=True)
survey_schema = SurveySchema()
surveys_schema = SurveySchema(many=True)
response_schema = SurveyResponseSchema()
responses_schema = SurveyResponseSchema(many=True)
