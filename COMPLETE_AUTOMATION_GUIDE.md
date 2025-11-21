# Complete Automation Guide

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
