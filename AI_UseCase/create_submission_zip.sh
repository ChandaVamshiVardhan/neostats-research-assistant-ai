#!/bin/bash

# NeoStats AI Challenge - Submission ZIP Creator
# This script creates a clean ZIP file for submission without virtual environments

echo "🎯 NeoStats AI Challenge - Creating Submission ZIP"
echo "=================================================="
echo ""

# Set the project directory
PROJECT_DIR="AI_UseCase"
OUTPUT_NAME="NeoStats_Research_Assistant_AI_Submission.zip"

# Check if we're in the right directory
if [ ! -d "$PROJECT_DIR" ]; then
    echo "❌ Error: $PROJECT_DIR directory not found!"
    echo "   Please run this script from the parent directory."
    exit 1
fi

echo "📦 Creating submission package..."
echo ""

# Create ZIP file excluding unwanted directories and files
zip -r "$OUTPUT_NAME" "$PROJECT_DIR" \
    -x "*.pyc" \
    -x "*__pycache__*" \
    -x "*venv*" \
    -x "*env*" \
    -x "*.git*" \
    -x "*secrets.toml" \
    -x "*.DS_Store" \
    -x "*.log" \
    -x "*.egg-info*"

# Check if ZIP was created successfully
if [ -f "$OUTPUT_NAME" ]; then
    FILE_SIZE=$(du -h "$OUTPUT_NAME" | cut -f1)
    echo ""
    echo "✅ Success! Submission ZIP created:"
    echo "   📦 File: $OUTPUT_NAME"
    echo "   📊 Size: $FILE_SIZE"
    echo ""
    echo "📋 What's included:"
    echo "   ✅ All source code"
    echo "   ✅ Configuration files"
    echo "   ✅ Documentation"
    echo "   ✅ Requirements.txt"
    echo "   ✅ .streamlit/secrets.toml.example (template only)"
    echo ""
    echo "🚫 What's excluded:"
    echo "   ❌ Virtual environments (venv/env)"
    echo "   ❌ Cache files (__pycache__)"
    echo "   ❌ Secrets (secrets.toml)"
    echo "   ❌ Git files"
    echo ""
    echo "🎉 Ready to submit!"
else
    echo "❌ Error: Failed to create ZIP file"
    exit 1
fi

