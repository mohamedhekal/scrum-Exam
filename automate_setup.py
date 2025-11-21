#!/usr/bin/env python3
"""
Complete automation script for Scrum Exam peer review setup.
This script will help set up everything needed for the peer review.
"""

import os
import json
import subprocess
import sys
import requests
from pathlib import Path

REPO_OWNER = "mohamedhekal"
REPO_NAME = "scrum-Exam"
REPO_URL = f"https://github.com/{REPO_OWNER}/{REPO_NAME}"

def check_git_repo():
    """Check if current directory is a git repo"""
    try:
        result = subprocess.run(['git', 'rev-parse', '--git-dir'], 
                              capture_output=True, text=True)
        return result.returncode == 0
    except:
        return False

def init_git_repo():
    """Initialize git repository if not already initialized"""
    if not check_git_repo():
        print("Initializing git repository...")
        subprocess.run(['git', 'init'], check=True)
        subprocess.run(['git', 'branch', '-M', 'main'], check=True)
        print("✅ Git repository initialized")
    else:
        print("✅ Git repository already initialized")

def create_issue_templates():
    """Create issue templates"""
    template_dir = Path('.github/ISSUE_TEMPLATE')
    template_dir.mkdir(parents=True, exist_ok=True)
    
    # User Story Template
    user_story_template = """---
name: User Story
about: Template for creating user stories following Scrum format
title: '[STORY] '
labels: ''
assignees: ''
---

## User Story
As a **[user type]**, I need **[functionality]**, so that **[benefit/value]**.

## Acceptance Criteria
```gherkin
Given [initial context]
When [action]
Then [expected outcome]
```

## Additional Context
Add any other context, screenshots, or information about the story here.

## Story Points
- [ ] 1
- [ ] 2
- [ ] 3
- [ ] 5
- [ ] 8
- [ ] 13

## Labels
- [ ] enhancement
- [ ] bug
- [ ] feature
- [ ] technical-debt
"""
    
    # Bug Report Template
    bug_template = """---
name: Bug Report
about: Create a report to help us improve
title: '[BUG] '
labels: bug
assignees: ''
---

## Description
A clear and concise description of what the bug is.

## Steps to Reproduce
1. Go to '...'
2. Click on '...'
3. Scroll down to '...'
4. See error

## Expected Behavior
A clear and concise description of what you expected to happen.

## Actual Behavior
A clear and concise description of what actually happened.

## Acceptance Criteria (for fixing)
```gherkin
Given [initial context]
When [action]
Then [expected outcome]
```
"""
    
    (template_dir / 'user_story.md').write_text(user_story_template)
    (template_dir / 'bug_report.md').write_text(bug_template)
    print("✅ Issue templates created")

def create_sample_issues_file():
    """Create a file with sample issues that can be created"""
    sample_issues = {
        "product_backlog": [
            {
                "title": "User Authentication",
                "body": """## User Story
As a **user**, I need **to log in to my account**, so that **I can access my personal dashboard**.

## Acceptance Criteria
```gherkin
Given I am on the login page
When I enter valid credentials and click login
Then I should be redirected to the dashboard
```

## Story Points: 5
## Labels: feature, enhancement""",
                "labels": ["feature", "enhancement"],
                "milestone": None
            },
            {
                "title": "User Registration",
                "body": """## User Story
As a **new user**, I need **to create an account**, so that **I can access the application**.

## Acceptance Criteria
```gherkin
Given I am on the registration page
When I fill in valid information and submit
Then my account should be created and I should be logged in
```

## Story Points: 8
## Labels: feature, enhancement""",
                "labels": ["feature", "enhancement"],
                "milestone": None
            }
        ],
        "sprint_backlog": [
            {
                "title": "Implement Login API",
                "body": """## User Story
As a **developer**, I need **to implement the login API endpoint**, so that **users can authenticate**.

## Acceptance Criteria
```gherkin
Given a user submits login credentials
When the credentials are valid
Then return a JWT token
```

## Story Points: 3
## Labels: feature, backend
## Milestone: Sprint 1""",
                "labels": ["feature", "backend"],
                "milestone": "Sprint 1",
                "assignee": REPO_OWNER
            }
        ],
        "technical_debt": [
            {
                "title": "Refactor Authentication Module (Requirement 9)",
                "body": """## User Story
As a **developer**, I need **to refactor the authentication module**, so that **the code is more maintainable**.

## Acceptance Criteria
```gherkin
Given the current authentication code
When I refactor it
Then it should maintain all existing functionality
```

## Story Points: 5
## Labels: technical-debt, refactor""",
                "labels": ["technical-debt", "refactor"],
                "milestone": None
            },
            {
                "title": "Update Dependencies (Requirement 10)",
                "body": """## User Story
As a **developer**, I need **to update outdated dependencies**, so that **the application is secure**.

## Acceptance Criteria
```gherkin
Given outdated dependencies exist
When I update them
Then all tests should pass
```

## Story Points: 3
## Labels: technical-debt, maintenance""",
                "labels": ["technical-debt", "maintenance"],
                "milestone": None
            }
        ]
    }
    
    with open('sample_issues.json', 'w') as f:
        json.dump(sample_issues, f, indent=2)
    print("✅ Sample issues file created")

def create_github_api_script():
    """Create a script to interact with GitHub API"""
    # The script is already created directly as github_api_setup.py
    # Just make it executable
    if os.path.exists('github_api_setup.py'):
        os.chmod('github_api_setup.py', 0o755)
        print("✅ GitHub API setup script ready")
    else:
        print("⚠️  github_api_setup.py not found")

def create_git_setup_script():
    """Create a script to set up git and push files"""
    script_content = """#!/bin/bash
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
"""
    
    with open('setup_and_push.sh', 'w') as f:
        f.write(script_content)
    
    os.chmod('setup_and_push.sh', 0o755)
    print("✅ Git setup script created")

def create_complete_guide():
    """Create a complete guide"""
    guide = """# Complete Automation Guide

## Step 1: Push Issue Templates to GitHub

Run the setup script:
```bash
./setup_and_push.sh
```

Or manually:
```bash
git init
git remote add origin https://github.com/mohamedhekal/scrum-Exam.git
git add .
git commit -m "Add issue templates"
git push -u origin main
```

## Step 2: Create Issues, Milestones, and Labels via API

1. Get a GitHub Personal Access Token:
   - Go to: https://github.com/settings/tokens
   - Click "Generate new token (classic)"
   - Select scopes: `repo` (full control)
   - Copy the token

2. Run the API script:
```bash
python3 github_api_setup.py YOUR_TOKEN_HERE
```

This will:
- ✅ Create all necessary labels
- ✅ Create a milestone "Sprint 1"
- ✅ Create sample issues (Product Backlog, Sprint Backlog, Technical Debt)

## Step 3: Set Up Project Board

1. Go to: https://github.com/mohamedhekal/scrum-Exam/projects
2. Create a new Project (if needed) or use existing
3. Add columns: "Product Backlog", "Sprint Backlog", "In Progress", "Done"
4. Add issues to appropriate columns:
   - Product Backlog issues → "Product Backlog" column
   - Sprint Backlog issues → "Sprint Backlog" column
   - Move some Sprint Backlog issues to "In Progress"

## Step 4: Assign Yourself to In Progress Issues

1. Go to issues in "In Progress" column
2. Click on each issue
3. In the right sidebar, under "Assignees", click and select yourself

## Step 5: Take Burndown Chart Screenshot

1. Go to your Project board
2. Click "Insights" tab
3. Select "Sprint 1" from the dropdown
4. View the Burndown chart
5. Take a screenshot (Cmd+Shift+4 on Mac)

## Step 6: Verify Everything

Use the checklist in PEER_REVIEW_CHECKLIST.md to verify all requirements.

## Your Answers:

**Task 1:** https://github.com/mohamedhekal/scrum-Exam/projects/1
(Replace /1 with your actual project number)

**Task 2:** Yes (after pushing issue templates)

**Task 3:** Yes (all issues follow "As a... I need... So that...")

**Task 4:** Yes (all issues have Gherkin acceptance criteria)

**Task 5:** Yes (all issues have labels)

**Task 6:** Yes (Sprint Backlog issues have story point labels)

**Task 7:** Yes (Milestone "Sprint 1" created)

**Task 8:** Yes (Sprint Backlog issues assigned to milestone)

**Task 9:** Yes (In Progress issues assigned to you)

**Task 10:** [Upload your burndown chart screenshot]

**Task 11:** Yes (Requirements 9 & 10 have technical-debt labels)
"""
    
    with open('COMPLETE_AUTOMATION_GUIDE.md', 'w') as f:
        f.write(guide)
    print("✅ Complete automation guide created")

def main():
    print("=" * 60)
    print("Scrum Exam Peer Review - Complete Automation Setup")
    print("=" * 60)
    print()
    
    # Initialize git
    init_git_repo()
    print()
    
    # Create issue templates
    create_issue_templates()
    print()
    
    # Create sample issues file
    create_sample_issues_file()
    print()
    
    # Create GitHub API script
    create_github_api_script()
    print()
    
    # Create git setup script
    create_git_setup_script()
    print()
    
    # Create complete guide
    create_complete_guide()
    print()
    
    print("=" * 60)
    print("✅ All automation files created!")
    print("=" * 60)
    print()
    print("Next steps:")
    print("1. Read: COMPLETE_AUTOMATION_GUIDE.md")
    print("2. Run: ./setup_and_push.sh (to push issue templates)")
    print("3. Run: python3 github_api_setup.py [YOUR_TOKEN] (to create issues)")
    print()
    print("Get GitHub token from: https://github.com/settings/tokens")

if __name__ == "__main__":
    main()

