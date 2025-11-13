#!/bin/bash

echo "🚀 Deploying Indonesia Shipping Tracker API"

# Create deployment package
echo "📦 Creating deployment package..."
zip -r api-deployment.zip . \
  -x "venv/*" \
  -x "*.git*" \
  -x "__pycache__/*" \
  -x "*.pyc" \
  -x ".env" \
  -x "node_modules/*"

echo "✅ Deployment package created: api-deployment.zip"
echo ""
echo "📋 Next steps:"
echo "1. Go to RapidAPI Studio → Gateway tab"
echo "2. Select 'Upload' option"
echo "3. Upload api-deployment.zip"
echo "4. Set entry point: main.py"
echo "5. Set port: 8000"
echo "6. Deploy!"