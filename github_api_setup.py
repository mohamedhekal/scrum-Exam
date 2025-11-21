#!/usr/bin/env python3
'''
GitHub API script to create issues, milestones, labels, etc.
Requires: pip install requests
Usage: python3 github_api_setup.py [GITHUB_TOKEN]
'''

import sys
import requests
import json
from pathlib import Path

REPO_OWNER = "mohamedhekal"
REPO_NAME = "scrum-Exam"
BASE_URL = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}"

def get_headers(token):
    return {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }

def create_milestone(token, title, description="", due_on=None):
    """Create a milestone"""
    url = f"{BASE_URL}/milestones"
    headers = get_headers(token)
    data = {
        "title": title,
        "description": description,
        "state": "open"
    }
    if due_on:
        data["due_on"] = due_on
    
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 201:
        print(f"✅ Created milestone: {title}")
        return response.json()
    else:
        print(f"❌ Failed to create milestone: {response.status_code} - {response.text}")
        return None

def create_label(token, name, color, description=""):
    """Create a label"""
    url = f"{BASE_URL}/labels"
    headers = get_headers(token)
    data = {
        "name": name,
        "color": color,
        "description": description
    }
    
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 201:
        print(f"✅ Created label: {name}")
        return True
    elif response.status_code == 422:
        print(f"ℹ️  Label {name} already exists")
        return True
    else:
        print(f"❌ Failed to create label {name}: {response.status_code}")
        return False

def create_issue(token, title, body, labels=None, assignee=None, milestone=None):
    """Create an issue"""
    url = f"{BASE_URL}/issues"
    headers = get_headers(token)
    data = {
        "title": title,
        "body": body
    }
    if labels:
        data["labels"] = labels
    if assignee:
        data["assignees"] = [assignee]
    if milestone:
        # Milestone should be a number (milestone ID)
        data["milestone"] = milestone
    
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 201:
        print(f"✅ Created issue: {title}")
        return response.json()
    else:
        print(f"❌ Failed to create issue {title}: {response.status_code} - {response.text}")
        return None

def get_milestone_id(token, milestone_title):
    """Get milestone ID by title"""
    url = f"{BASE_URL}/milestones"
    headers = get_headers(token)
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        milestones = response.json()
        for milestone in milestones:
            if milestone["title"] == milestone_title:
                return milestone["number"]
    return None

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 github_api_setup.py [GITHUB_TOKEN]")
        print("Get your token from: https://github.com/settings/tokens")
        print("Required scopes: repo (full control of private repositories)")
        sys.exit(1)
    
    token = sys.argv[1]
    
    print("🚀 Setting up GitHub repository for peer review...")
    print()
    
    # Create labels
    print("Creating labels...")
    labels = [
        ("feature", "0e8a16", "New feature"),
        ("bug", "d73a4a", "Something isn't working"),
        ("enhancement", "a2eeef", "New feature or request"),
        ("technical-debt", "fbca04", "Technical debt"),
        ("refactor", "0052cc", "Code refactoring"),
        ("backend", "1d76db", "Backend related"),
        ("frontend", "bfd4f2", "Frontend related"),
        ("story-points-1", "ededed", "1 story point"),
        ("story-points-2", "ededed", "2 story points"),
        ("story-points-3", "ededed", "3 story points"),
        ("story-points-5", "ededed", "5 story points"),
        ("story-points-8", "ededed", "8 story points"),
    ]
    
    for name, color, description in labels:
        create_label(token, name, color, description)
    
    print()
    
    # Create milestone
    print("Creating milestone...")
    milestone = create_milestone(token, "Sprint 1", "First sprint for the scrum exam project")
    milestone_id = milestone["number"] if milestone else None
    
    print()
    
    # Load sample issues
    if Path('sample_issues.json').exists():
        with open('sample_issues.json', 'r') as f:
            sample_issues = json.load(f)
        
        # Create Product Backlog issues
        print("Creating Product Backlog issues...")
        for issue in sample_issues.get("product_backlog", []):
            create_issue(token, issue["title"], issue["body"], issue.get("labels", []))
        
        print()
        
        # Create Sprint Backlog issues
        print("Creating Sprint Backlog issues...")
        for issue in sample_issues.get("sprint_backlog", []):
            create_issue(
                token, 
                issue["title"], 
                issue["body"], 
                issue.get("labels", []),
                issue.get("assignee"),
                milestone_id
            )
        
        print()
        
        # Create Technical Debt issues
        print("Creating Technical Debt issues...")
        for issue in sample_issues.get("technical_debt", []):
            create_issue(token, issue["title"], issue["body"], issue.get("labels", []))
    
    print()
    print("✅ Setup complete!")
    print()
    print("Next steps:")
    print("1. Go to your Project board and organize issues into columns")
    print("2. Move Sprint Backlog issues to 'In Progress' and assign yourself")
    print("3. Take a screenshot of the burndown chart from Insights tab")

if __name__ == "__main__":
    main()

