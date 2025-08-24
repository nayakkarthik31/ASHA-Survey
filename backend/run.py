from app import create_app, db
from app.models import Survey, Question, SurveyResponse, Answer

app = create_app()

@app.cli.command("init-db")
def init_db():
    """Initialize the database."""
    db.create_all()
    print('Initialized the database.')

@app.cli.command("seed-db")
def seed_db():
    """Seed the database with sample data."""
    # Create sample survey
    survey = Survey(
        user_name="demo_user",
        survey_name="Customer Satisfaction Survey",
        version="1.0",
        description="A sample survey to demonstrate functionality"
    )
    
    db.session.add(survey)
    db.session.commit()
    
    # Create sample questions
    questions = [
        Question(
            survey_id=survey.id,
            question_text="How satisfied are you with our service?",
            question_type="multiple_choice",
            order_index=1,
            options=["Very Satisfied", "Satisfied", "Neutral", "Dissatisfied", "Very Dissatisfied"]
        ),
        Question(
            survey_id=survey.id,
            question_text="What aspects of our service could be improved?",
            question_type="text",
            order_index=2
        ),
        Question(
            survey_id=survey.id,
            question_text="Would you recommend our service to others?",
            question_type="multiple_choice",
            order_index=3,
            options=["Yes", "No", "Maybe"]
        )
    ]
    
    for question in questions:
        db.session.add(question)
    
    db.session.commit()
    print('Database seeded with sample data.')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)
