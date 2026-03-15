#!/bin/bash

# GeeksforGeeks Campus Club Portal - Setup Script for Linux/macOS

echo ""
echo "===================================================="
echo " GFG Campus Club Portal - Setup"
echo "===================================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ using:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-venv"
    echo "  macOS: brew install python3"
    exit 1
fi

echo "[1/5] Python found: $(python3 --version)"

echo "[2/5] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    exit 1
fi

echo "[3/5] Activating virtual environment..."
source venv/bin/activate

echo "[4/5] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo "[5/5] Setup complete!"
echo ""
echo "===================================================="
echo " NEXT STEPS:"
echo "===================================================="
echo ""
echo "1. Create MySQL database:"
echo "   mysql -u root -p"
echo "   CREATE DATABASE gfg_portal;"
echo ""
echo "2. Update database credentials in config.py or create .env file"
echo ""
echo "3. Activate virtual environment (if not already activated):"
echo "   source venv/bin/activate"
echo ""
echo "4. Run the application:"
echo "   python app.py"
echo ""
echo "5. Open browser and go to: http://localhost:5000"
echo ""
echo "===================================================="
echo ""
