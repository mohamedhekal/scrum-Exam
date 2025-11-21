#!/bin/bash
# Git setup and push script

echo "🚀 Setting up git repository and pushing to GitHub..."
echo ""

# Check if remote exists
if git remote get-url origin &>/dev/null; then
    echo "✅ Remote 'origin' already exists"
    REMOTE_URL=$(git remote get-url origin)
    echo "   Current remote: $REMOTE_URL"
else
    echo "📝 Adding remote repository..."
    git remote add origin https://github.com/mohamedhekal/scrum-Exam.git
    echo "✅ Remote added"
fi

# Add all files
echo ""
echo "📦 Adding files..."
git add .

# Commit
echo ""
echo "💾 Committing changes..."
git commit -m "Add issue templates and peer review setup files" || echo "No changes to commit"

# Push
echo ""
echo "📤 Pushing to GitHub..."
echo "Note: You may need to authenticate or set up credentials"
git push -u origin main || git push -u origin master

echo ""
echo "✅ Done! Files pushed to GitHub"
echo ""
echo "Next steps:"
echo "1. Run: python3 github_api_setup.py [YOUR_GITHUB_TOKEN]"
echo "   Get token from: https://github.com/settings/tokens"
echo "2. Set up your Project board on GitHub"
echo "3. Organize issues into columns"
