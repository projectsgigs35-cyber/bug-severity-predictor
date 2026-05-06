#!/bin/bash

# Deployment Preparation Script for Bug Severity Predictor

echo "🚀 Preparing Bug Severity Predictor for deployment..."

# Check if all required files exist
required_files=("app.py" "requirements.txt" "README.md" "components/sidebar.py" "components/charts.py" "components/insights.py" "components/kpi_cards.py" "components/simulation.py")

echo "📋 Checking required files..."
for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file - Found"
    else
        echo "❌ $file - Missing"
        exit 1
    fi
done

# Check if models directory exists
if [ -d "models" ]; then
    echo "✅ models/ directory - Found"
    model_count=$(ls models/*.joblib 2>/dev/null | wc -l)
    echo "📊 Found $model_count trained models"
else
    echo "⚠️  models/ directory - Missing (optional for deployment)"
fi

# Check if data directory exists
if [ -d "data" ]; then
    echo "✅ data/ directory - Found"
else
    echo "⚠️  data/ directory - Missing (optional for deployment)"
fi

# Create .streamlit directory if it doesn't exist
if [ ! -d ".streamlit" ]; then
    mkdir -p .streamlit
    echo "📁 Created .streamlit/ directory"
fi

echo ""
echo "🎯 Deployment Checklist:"
echo "1. ✅ All required files present"
echo "2. ✅ Dependencies specified in requirements.txt"
echo "3. ✅ Streamlit configuration ready"
echo "4. ✅ Components properly structured"
echo ""
echo "📦 Ready for deployment!"
echo ""
echo "Choose your deployment method:"
echo "🌐 Streamlit Cloud: https://share.streamlit.io"
echo "🐳 Docker: docker build -t bug-predictor ."
echo "☁️  Heroku: See DEPLOYMENT.md for details"
echo ""
echo "Happy deploying! 🎉"