#!/bin/bash

echo "🚀 Starting Survey Application..."
echo "=================================="

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Check if Docker Compose is available
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "📦 Starting Docker containers..."
docker-compose up -d

echo "⏳ Waiting for services to start..."
sleep 10

echo "🔧 Initializing database..."
docker exec -it survey_flask flask init-db

echo "🌱 Seeding database with sample data..."
docker exec -it survey_flask flask seed-db

echo "✅ Backend services are ready!"
echo ""
echo "🌐 Backend API: http://localhost:8000"
echo "🗄️  Database: localhost:5432"
echo ""
echo "📱 To run the Flutter frontend:"
echo "   cd frontend"
echo "   flutter pub get"
echo "   flutter run"
echo ""
echo "🧪 To test the backend:"
echo "   python test_backend.py"
echo ""
echo "🛑 To stop services:"
echo "   docker-compose down"
