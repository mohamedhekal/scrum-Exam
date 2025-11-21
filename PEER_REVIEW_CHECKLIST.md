# Peer Review Checklist

## Task 1: GitHub Kanban Board URL (1 pt)
- [ ] Ensure your GitHub repository is public
- [ ] Go to your repository → Projects tab
- [ ] Copy the URL of your kanban board
- **URL to submit:** _________________________

## Task 2: GitHub Issue Template (1 pt)
- [ ] Check if `.github/ISSUE_TEMPLATE` folder exists in your repository
- [ ] Verify it contains at least one issue template file (e.g., `bug_report.md`, `feature_request.md`)
- **Answer:** Yes / No

## Task 3: Story Template Format (2 pts)
- [ ] Verify all user stories follow: "As a... I need... So that..."
- [ ] Check Product Backlog and Sprint Backlog issues
- **Answer:** Yes / No

## Task 4: Acceptance Criteria - Gherkin Syntax (2 pts)
- [ ] Verify all stories have acceptance criteria using: "Given... When... Then..."
- [ ] Check that acceptance criteria are in the issue descriptions
- **Answer:** Yes / No

## Task 5: Labels on All Stories (2 pts)
- [ ] Check Product Backlog - all issues have labels
- [ ] Check Sprint Backlog - all issues have labels
- [ ] Verify labels are applied (e.g., "enhancement", "bug", "feature", etc.)
- **Answer:** Yes / No

## Task 6: Estimates on Stories (2 pts)
- [ ] Check Sprint Backlog - all issues have story point estimates
- [ ] Verify estimates are visible in the kanban board or issue labels
- **Answer:** Yes / No

## Task 7: Sprint or Milestone with Title (2 pts)
- [ ] Check if you created a Milestone in GitHub
- [ ] Verify the Milestone has a descriptive title (e.g., "Sprint 1", "Sprint 1 - User Authentication")
- **Answer:** Yes / No

## Task 8: Sprint/Milestone Assigned to Stories (2 pts)
- [ ] Check Sprint Backlog issues - all should be assigned to the Milestone
- [ ] Verify in the issue view that the Milestone is selected
- **Answer:** Yes / No

## Task 9: Stories Assigned to Yourself (2 pts)
- [ ] Check all issues in "In Progress" column
- [ ] Verify you are assigned as the assignee on these issues
- **Answer:** Yes / No

## Task 10: Burndown Chart Screenshot (2 pts)
- [ ] Go to your Project board → Insights tab
- [ ] Navigate to Burndown chart
- [ ] Take a screenshot showing the burndown chart for your Sprint/Milestone
- **File to upload:** _________________________

## Task 11: Technical Debt Labels (2 pts)
- [ ] Find issues for requirements 9 and 10
- [ ] Verify they have a "technical-debt" label (or similar)
- **Answer:** Yes / No

---

## Quick Verification Steps:

1. **Check Repository Settings:**
   - Repository → Settings → Scroll down to "Danger Zone"
   - Ensure repository visibility is set to "Public"

2. **Check Issue Templates:**
   ```bash
   # In your repository, verify:
   .github/ISSUE_TEMPLATE/
   ```

3. **Check Project Board:**
   - Repository → Projects tab
   - Ensure kanban board is set up with columns (e.g., To Do, In Progress, Done)

4. **Check Milestones:**
   - Repository → Issues → Milestones
   - Verify at least one Milestone exists with a title

5. **Check Burndown Chart:**
   - Project board → Insights → Burndown
   - Ensure you have a Sprint/Milestone selected to view the chart

