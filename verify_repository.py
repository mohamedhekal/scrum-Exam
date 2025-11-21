#!/usr/bin/env python3
"""
Script to help verify GitHub repository requirements for peer review.
This script uses GitHub API to check various requirements.
"""

import requests
import json
import sys

REPO_URL = "https://github.com/mohamedhekal/scrum-Exam"
REPO_API = "https://api.github.com/repos/mohamedhekal/scrum-Exam"

def check_repository_public():
    """Check if repository is public"""
    try:
        response = requests.get(REPO_API)
        if response.status_code == 200:
            data = response.json()
            is_private = data.get('private', True)
            return not is_private, data.get('html_url', '')
        return False, None
    except Exception as e:
        print(f"Error checking repository: {e}")
        return None, None

def check_issue_templates():
    """Check if issue templates exist"""
    try:
        url = f"{REPO_API}/contents/.github/ISSUE_TEMPLATE"
        response = requests.get(url)
        if response.status_code == 200:
            templates = response.json()
            if isinstance(templates, list) and len(templates) > 0:
                return True, [t.get('name', '') for t in templates]
        return False, []
    except Exception as e:
        return False, []

def check_issues():
    """Check issues for story format, labels, estimates, etc."""
    try:
        url = f"{REPO_API}/issues?state=all&per_page=100"
        response = requests.get(url)
        if response.status_code == 200:
            issues = response.json()
            return True, issues
        return False, []
    except Exception as e:
        return False, []

def check_milestones():
    """Check for milestones"""
    try:
        url = f"{REPO_API}/milestones"
        response = requests.get(url)
        if response.status_code == 200:
            milestones = response.json()
            return True, milestones
        return False, []
    except Exception as e:
        return False, []

def analyze_story_format(issue_body):
    """Check if story follows 'As a... I need... So that...' format"""
    if not issue_body:
        return False
    body_lower = issue_body.lower()
    has_as_a = 'as a' in body_lower
    has_i_need = 'i need' in body_lower
    has_so_that = 'so that' in body_lower
    return has_as_a and has_i_need and has_so_that

def analyze_gherkin(issue_body):
    """Check if acceptance criteria use Gherkin syntax"""
    if not issue_body:
        return False
    body_lower = issue_body.lower()
    has_given = 'given' in body_lower
    has_when = 'when' in body_lower
    has_then = 'then' in body_lower
    return has_given and has_when and has_then

def main():
    print("=" * 60)
    print("GitHub Repository Verification for Peer Review")
    print("=" * 60)
    print(f"\nRepository: {REPO_URL}\n")
    
    # Task 1: Check if repository is public
    print("Task 1: Repository Public Status")
    is_public, repo_url = check_repository_public()
    if is_public is None:
        print("  ⚠️  Could not verify (API access may be limited)")
    elif is_public:
        print(f"  ✅ Repository is PUBLIC")
        print(f"  📋 Kanban Board URL: {repo_url}/projects")
    else:
        print("  ❌ Repository is PRIVATE - Make it public!")
    print()
    
    # Task 2: Check issue templates
    print("Task 2: Issue Templates")
    has_templates, template_list = check_issue_templates()
    if has_templates:
        print(f"  ✅ Issue templates found: {len(template_list)}")
        for template in template_list:
            print(f"     - {template}")
    else:
        print("  ❌ No issue templates found in .github/ISSUE_TEMPLATE/")
    print()
    
    # Task 3-11: Check issues
    print("Task 3-11: Analyzing Issues")
    has_issues, issues = check_issues()
    if has_issues and issues:
        print(f"  ✅ Found {len(issues)} issues")
        
        # Analyze story format
        stories_with_format = sum(1 for issue in issues if analyze_story_format(issue.get('body', '')))
        print(f"  Task 3 (Story Format): {stories_with_format}/{len(issues)} issues follow 'As a... I need... So that...'")
        
        # Analyze Gherkin
        stories_with_gherkin = sum(1 for issue in issues if analyze_gherkin(issue.get('body', '')))
        print(f"  Task 4 (Gherkin): {stories_with_gherkin}/{len(issues)} issues have Gherkin acceptance criteria")
        
        # Check labels
        issues_with_labels = sum(1 for issue in issues if issue.get('labels', []))
        print(f"  Task 5 (Labels): {issues_with_labels}/{len(issues)} issues have labels")
        
        # Check milestones
        issues_with_milestone = sum(1 for issue in issues if issue.get('milestone'))
        print(f"  Task 8 (Milestone Assignment): {issues_with_milestone}/{len(issues)} issues assigned to milestone")
        
        # Check assignees
        issues_with_assignees = sum(1 for issue in issues if issue.get('assignees', []))
        print(f"  Task 9 (Assignees): {issues_with_assignees}/{len(issues)} issues have assignees")
        
    else:
        print("  ⚠️  Could not fetch issues or no issues found")
    print()
    
    # Check milestones
    print("Task 7: Milestones")
    has_milestones, milestones = check_milestones()
    if has_milestones and milestones:
        print(f"  ✅ Found {len(milestones)} milestone(s)")
        for milestone in milestones:
            print(f"     - {milestone.get('title', 'Untitled')} (State: {milestone.get('state', 'unknown')})")
    else:
        print("  ❌ No milestones found")
    print()
    
    print("=" * 60)
    print("Note: Some checks require manual verification:")
    print("  - Task 6: Story point estimates (may be in labels or custom fields)")
    print("  - Task 10: Burndown chart screenshot (must be taken from GitHub UI)")
    print("  - Task 11: Technical debt labels on requirements 9 & 10")
    print("=" * 60)

if __name__ == "__main__":
    main()

