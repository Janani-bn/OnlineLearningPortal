#!/bin/bash

echo "================================"
echo "Learning Portal - Setup & Run"
echo "================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "✓ Python 3 found"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt
echo "✓ Dependencies installed"

# Initialize database and load sample data
echo "Initializing database..."
cd backend
python load_sample_data.py
cd ..
echo "✓ Database initialized"

echo ""
echo "================================"
echo "Starting Flask Server..."
echo "================================"
echo ""
echo "Backend API: http://localhost:5000"
echo "Frontend: Open frontend/register.html in your browser"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start Flask server
cd backend
python app.py
