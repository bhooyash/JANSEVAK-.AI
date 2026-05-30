#!/bin/bash

echo "Setting up Community Issue Reporting Platform..."

# Create .env files if they don't exist
if [ ! -f backend/.env ]; then
    echo "Creating backend/.env from example..."
    cp backend/.env.example backend/.env
fi

if [ ! -f frontend/.env ]; then
    echo "Creating frontend/.env from example..."
    cp frontend/.env.example frontend/.env
fi

# Start Docker services
echo "Starting Docker services..."
docker-compose up -d postgres redis

# Wait for services to be healthy
echo "Waiting for PostgreSQL to be ready..."
until docker-compose exec -T postgres pg_isready -U postgres > /dev/null 2>&1; do
    sleep 1
done

echo "Waiting for Redis to be ready..."
until docker-compose exec -T redis redis-cli ping > /dev/null 2>&1; do
    sleep 1
done

echo ""
echo "✓ Development environment is ready!"
echo ""
echo "Next steps:"
echo "1. Backend setup:"
echo "   cd backend"
echo "   python -m venv venv"
echo "   source venv/bin/activate  # On Windows: venv\\Scripts\\activate"
echo "   pip install -r requirements.txt"
echo "   uvicorn main:app --reload"
echo ""
echo "2. Frontend setup:"
echo "   cd frontend"
echo "   npm install"
echo "   npm run dev"
echo ""
echo "Or use Docker Compose:"
echo "   docker-compose up"
echo ""
