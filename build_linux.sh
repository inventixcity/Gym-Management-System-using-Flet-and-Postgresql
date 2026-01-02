#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Check if .venv exists and activate it
if [ -d ".venv" ]; then
    echo "Activating virtual environment..."
    source .venv/bin/activate
else
    echo "Error: .venv directory not found."
    echo "Please run: python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Install PyInstaller if not installed
echo "Installing PyInstaller..."
pip install pyinstaller

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf build/ dist/

# Build the executable
echo "Building FitTrackPro executable..."
# --add-data syntax for Linux is source:dest
flet pack main.py --name FitTrackPro --add-data "assets:assets" --add-data "sql:sql"

echo ""
echo "----------------------------------------------------------------"
echo "Build Success!"
echo "----------------------------------------------------------------"
echo "Your executable is located at: dist/FitTrackPro"
echo ""
echo "To run it with your Azure Database credentials:"
echo "DB_HOST=<your-db-host> DB_USER=<your-db-user> DB_PASS=<your-db-password> ./dist/FitTrackPro"
