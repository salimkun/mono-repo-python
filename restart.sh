#!/bin/bash

echo "🔄 Restarting Artaku Application..."

# Stop all containers
echo "⏹️  Stopping all containers..."
docker-compose down

# Remove old containers and images (optional)
echo "🧹 Cleaning up old containers..."
docker-compose rm -f

# Start MySQL first
echo "🐬 Starting MySQL..."
docker-compose up -d mysql

# Wait for MySQL to be ready
echo "⏳ Waiting for MySQL to be ready..."
sleep 30

# Check MySQL health
echo "🔍 Checking MySQL health..."
docker-compose exec mysql mysqladmin ping -h localhost -u artaku_user -partaku_password

# Start backend
echo "🚀 Starting Backend..."
docker-compose up -d backend

# Wait a bit for backend to start
sleep 10

# Start frontend
echo "🌐 Starting Frontend..."
docker-compose up -d frontend

# Show status
echo "📊 Container Status:"
docker-compose ps

echo "✅ Application restarted successfully!"
echo "🌐 Frontend: http://localhost:5000"
echo "🔧 Backend API: http://localhost:8000"
echo "📚 Swagger Docs: http://localhost:8000/docs"
