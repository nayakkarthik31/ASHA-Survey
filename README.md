# Survey Application

A full-stack survey application built with Flask (backend) and Flutter (frontend), featuring comprehensive CRUD operations for surveys, questions, and responses.

## Features

- **Survey Management**: Create, read, update, and delete surveys
- **Question Types**: Support for multiple choice and text input questions
- **Response Collection**: Submit and view survey responses
- **User Identification**: Surveys are identified by user name, survey name, and version
- **Real-time Updates**: Live data synchronization between frontend and backend
- **Responsive Design**: Modern, mobile-friendly Flutter UI
- **Database Persistence**: PostgreSQL database with SQLAlchemy ORM

## Architecture

### Backend (Flask)
- **Framework**: Flask with application factory pattern
- **Database**: PostgreSQL with SQLAlchemy ORM
- **API**: RESTful API with proper error handling
- **Validation**: Marshmallow schemas for data validation
- **Containerization**: Docker with Docker Compose

### Frontend (Flutter)
- **Framework**: Flutter with Material Design 3
- **State Management**: Provider pattern for state management
- **HTTP Client**: HTTP package for API communication
- **UI Components**: Custom widgets following Flutter best practices

## Prerequisites

- Docker and Docker Compose
- Flutter SDK (for frontend development)
- Python 3.11+ (for backend development)

## Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd cursor-help-asha
```

### 2. Start the Backend Services
```bash
docker-compose up -d
```

This will start:
- PostgreSQL database on port 5432
- Flask backend on port 8000

### 3. Initialize the Database
```bash
# Access the Flask container
docker exec -it survey_flask bash

# Initialize database
flask init-db

# Seed with sample data (optional)
flask seed-db
```

### 4. Run the Flutter Frontend
```bash
cd frontend

# Install dependencies
flutter pub get

# Run the application
flutter run
```

## API Endpoints

### Surveys
- `GET /api/surveys` - List all surveys (with optional filtering)
- `GET /api/surveys/{id}` - Get survey by ID
- `POST /api/surveys` - Create new survey
- `PUT /api/surveys/{id}` - Update survey
- `DELETE /api/surveys/{id}` - Delete survey
- `GET /api/surveys/{id}/questions` - Get questions for a survey

### Responses
- `GET /api/responses` - List all responses (with optional filtering)
- `GET /api/responses/{id}` - Get response by ID
- `POST /api/responses` - Submit survey response
- `PUT /api/responses/{id}` - Update response
- `DELETE /api/responses/{id}` - Delete response
- `GET /api/responses/survey/{id}/summary` - Get survey summary statistics

## Database Schema

### Surveys Table
- `id`: Primary key
- `user_name`: Creator's name
- `survey_name`: Survey title
- `version`: Survey version
- `description`: Optional description
- `is_active`: Survey status
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

### Questions Table
- `id`: Primary key
- `survey_id`: Foreign key to surveys
- `question_text`: Question content
- `question_type`: 'multiple_choice' or 'text'
- `order_index`: Question order
- `is_required`: Required flag
- `options`: JSON array for multiple choice options

### Survey Responses Table
- `id`: Primary key
- `survey_id`: Foreign key to surveys
- `respondent_name`: Optional respondent name
- `submitted_at`: Submission timestamp

### Answers Table
- `id`: Primary key
- `response_id`: Foreign key to responses
- `question_id`: Foreign key to questions
- `answer_text`: Answer content

## Development

### Backend Development
```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Run Flask development server
flask run --host=0.0.0.0 --port=8000

# Run database migrations
flask db upgrade
```

### Frontend Development
```bash
cd frontend

# Install dependencies
flutter pub get

# Run in debug mode
flutter run

# Build for production
flutter build web
```

## Testing

### Backend Testing
```bash
cd backend
python -m pytest
```

### Frontend Testing
```bash
cd frontend
flutter test
```

## Deployment

### Production Backend
```bash
# Build production image
docker build -t survey-backend:prod ./backend

# Run with Gunicorn
docker run -p 8000:8000 survey-backend:prod
```

### Production Frontend
```bash
cd frontend
flutter build web
# Deploy the build/web directory to your web server
```

## Configuration

### Environment Variables
- `DATABASE_URL`: PostgreSQL connection string
- `FLASK_ENV`: Environment (development/production)
- `SECRET_KEY`: Flask secret key

### Docker Configuration
- PostgreSQL: Port 5432
- Flask Backend: Port 8000
- Flutter Frontend: Port 3000 (when running locally)

## Contributing

1. Follow the cursor rules for both Flask and Flutter
2. Ensure all tests pass
3. Follow the established code structure
4. Add proper documentation for new features

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please create an issue in the repository.
