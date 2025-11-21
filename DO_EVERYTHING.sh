#!/bin/bash
# Master script to automate everything for peer review setup

set -e  # Exit on error

echo "============================================================"
echo "🚀 Complete Automation for Scrum Exam Peer Review"
echo "============================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Step 1: Run Python automation
echo -e "${GREEN}Step 1:${NC} Running Python automation script..."
python3 automate_setup.py
echo ""

# Step 2: Set up git and push
echo -e "${GREEN}Step 2:${NC} Setting up git repository..."
if ! git remote get-url origin &>/dev/null; then
    echo "Adding remote repository..."
    git remote add origin https://github.com/mohamedhekal/scrum-Exam.git
fi

echo ""
echo -e "${YELLOW}Adding files to git...${NC}"
git add .

echo ""
echo -e "${YELLOW}Committing changes...${NC}"
git commit -m "Add issue templates and peer review setup files" || echo "No changes to commit"

echo ""
echo -e "${YELLOW}Pushing to GitHub...${NC}"
echo -e "${RED}Note:${NC} You may need to authenticate. If prompted:"
echo "  - Use your GitHub username"
echo "  - Use a Personal Access Token as password (not your GitHub password)"
echo "  - Get token from: https://github.com/settings/tokens"
echo ""
git push -u origin main 2>&1 || git push -u origin master 2>&1 || {
    echo ""
    echo -e "${YELLOW}Push failed. This is normal if you haven't set up authentication.${NC}"
    echo "You can push manually later or set up authentication."
}

echo ""
echo "============================================================"
echo -e "${GREEN}✅ Local setup complete!${NC}"
echo "============================================================"
echo ""
echo "Next steps:"
echo ""
echo "1. ${YELLOW}Get a GitHub Personal Access Token:${NC}"
echo "   - Go to: https://github.com/settings/tokens"
echo "   - Click 'Generate new token (classic)'"
echo "   - Select scope: 'repo' (full control)"
echo "   - Copy the token"
echo ""
echo "2. ${YELLOW}Run the API script to create issues, milestones, and labels:${NC}"
echo "   python3 github_api_setup.py YOUR_TOKEN_HERE"
echo ""
echo "3. ${YELLOW}Set up your Project board on GitHub:${NC}"
echo "   - Go to: https://github.com/mohamedhekal/scrum-Exam/projects"
echo "   - Create or use existing Project"
echo "   - Add columns: 'Product Backlog', 'Sprint Backlog', 'In Progress', 'Done'"
echo ""
echo "4. ${YELLOW}Organize issues:${NC}"
echo "   - Move issues to appropriate columns"
echo "   - Assign yourself to 'In Progress' issues"
echo ""
echo "5. ${YELLOW}Take burndown chart screenshot:${NC}"
echo "   - Go to Project board → Insights tab"
echo "   - Select your Sprint/Milestone"
echo "   - Take screenshot"
echo ""
echo "See COMPLETE_AUTOMATION_GUIDE.md for detailed instructions."

