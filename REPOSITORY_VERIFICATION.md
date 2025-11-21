# Repository Verification Guide
## For: https://github.com/mohamedhekal/scrum-Exam

### Step-by-Step Verification Instructions

## Task 1: Kanban Board URL (1 pt)

1. Go to: https://github.com/mohamedhekal/scrum-Exam
2. Click on the **"Projects"** tab (or look for "Projects" in the top navigation bar)
3. Click on your kanban board
4. Copy the URL from your browser
5. **Make sure your repository is PUBLIC:**
   - Go to: Settings → Scroll down to "Danger Zone"
   - If it says "Change visibility" and shows "Make private", your repo is already public ✅
   - If it says "Make public", click it to make it public

**Your Kanban Board URL should look like:**
```
https://github.com/mohamedhekal/scrum-Exam/projects/1
```
or
```
https://github.com/users/mohamedhekal/projects/1
```

---

## Task 2: Issue Template (1 pt)

1. Go to: https://github.com/mohamedhekal/scrum-Exam
2. Check if this file exists: `.github/ISSUE_TEMPLATE/` (any file inside)
3. You can check by going to: https://github.com/mohamedhekal/scrum-Exam/tree/main/.github/ISSUE_TEMPLATE
   - If you see files there → Answer: **Yes**
   - If you get a 404 error → Answer: **No**

**If missing, you can:**
- Use the templates I created in `.github/ISSUE_TEMPLATE/` folder
- Commit and push them to your repository

---

## Task 3: Story Template Format (2 pts)

1. Go to: https://github.com/mohamedhekal/scrum-Exam/issues
2. Open several issues from your Product Backlog and Sprint Backlog
3. Check if each story follows this format:
   ```
   As a [user type], I need [functionality], so that [benefit/value]
   ```
4. If ALL stories follow this format → Answer: **Yes**
5. If ANY story doesn't follow this format → Answer: **No**

**Example of correct format:**
> As a **user**, I need **to log in to my account**, so that **I can access my personal dashboard**.

---

## Task 4: Gherkin Acceptance Criteria (2 pts)

1. Go to your issues: https://github.com/mohamedhekal/scrum-Exam/issues
2. Open each story issue
3. Look for acceptance criteria that use:
   ```
   Given [context]
   When [action]
   Then [outcome]
   ```
4. If ALL stories have this format → Answer: **Yes**
5. If ANY story is missing this → Answer: **No**

**Example:**
```gherkin
Given I am on the login page
When I enter valid credentials and click login
Then I should be redirected to the dashboard
```

---

## Task 5: Labels on All Stories (2 pts)

1. Go to: https://github.com/mohamedhekal/scrum-Exam/issues
2. Check issues in your **Product Backlog** (all issues)
3. Check issues in your **Sprint Backlog** (issues in current sprint)
4. Each issue should have at least one label (shown as colored badges)
5. If ALL issues have labels → Answer: **Yes**
6. If ANY issue is missing labels → Answer: **No**

**To add labels:**
- Open an issue → Click "Labels" on the right sidebar → Select appropriate labels

---

## Task 6: Estimates on Stories (2 pts)

1. Go to your **Sprint Backlog** issues
2. Check if each issue has story point estimates
3. Estimates can be:
   - Labels like "story-points-1", "story-points-2", etc.
   - Or in the issue description
   - Or in GitHub Projects if you're using that feature
4. If ALL Sprint Backlog items have estimates → Answer: **Yes**
5. If ANY is missing → Answer: **No**

**Note:** Only Sprint Backlog needs estimates, not Product Backlog.

---

## Task 7: Sprint or Milestone with Title (2 pts)

1. Go to: https://github.com/mohamedhekal/scrum-Exam/milestones
2. Check if you have at least one Milestone
3. The Milestone should have a descriptive title (e.g., "Sprint 1", "Sprint 1 - User Authentication")
4. If you have a Milestone with a title → Answer: **Yes**
5. If no Milestone exists → Answer: **No**

**To create a Milestone:**
- Go to: Issues → Milestones → New milestone
- Add a title and optional due date

---

## Task 8: Milestone Assigned to Stories (2 pts)

1. Go to your **Sprint Backlog** issues
2. Open each issue
3. In the right sidebar, check if a Milestone is selected
4. If ALL Sprint Backlog issues are assigned to a Milestone → Answer: **Yes**
5. If ANY is missing → Answer: **No**

**To assign Milestone:**
- Open issue → Right sidebar → "Milestone" dropdown → Select your Milestone

---

## Task 9: Stories Assigned to Yourself (2 pts)

1. Go to your Project board (kanban view)
2. Look at issues in the **"In Progress"** column
3. Check if you (mohamedhekal) are assigned to these issues
4. Your name should appear in the "Assignees" section of each issue
5. If ALL "In Progress" issues are assigned to you → Answer: **Yes**
6. If ANY is missing → Answer: **No**

**To assign yourself:**
- Open issue → Right sidebar → "Assignees" → Click your username

---

## Task 10: Burndown Chart Screenshot (2 pts)

1. Go to your Project board: https://github.com/mohamedhekal/scrum-Exam/projects
2. Click on your kanban board
3. Click on the **"Insights"** tab (at the top of the board)
4. In the dropdown, select your Sprint/Milestone
5. You should see a **Burndown chart**
6. Take a screenshot (Cmd+Shift+4 on Mac, or use screenshot tool)
7. Save the screenshot
8. Upload it when submitting Task 10

**If you don't see Insights tab:**
- Make sure you're using GitHub Projects (not just Issues)
- The Insights tab appears when you have a Milestone with issues assigned

---

## Task 11: Technical Debt Labels (2 pts)

1. Find issues for **requirements 9 and 10**
   - These might be labeled as "Requirement 9" and "Requirement 10"
   - Or they might be specific issues you know are for these requirements
2. Open each of these issues
3. Check if they have a **"technical-debt"** label (or similar like "debt", "refactor")
4. If BOTH requirements 9 and 10 have technical debt labels → Answer: **Yes**
5. If either is missing → Answer: **No**

**To add technical debt label:**
- Open the issue → "Labels" → Create or select "technical-debt" label

---

## Quick Checklist Summary

- [ ] Repository is PUBLIC
- [ ] Kanban board URL copied
- [ ] Issue templates exist in `.github/ISSUE_TEMPLATE/`
- [ ] All stories use "As a... I need... So that..." format
- [ ] All stories have Gherkin acceptance criteria (Given/When/Then)
- [ ] All Product Backlog and Sprint Backlog issues have labels
- [ ] All Sprint Backlog issues have story point estimates
- [ ] At least one Milestone exists with a title
- [ ] All Sprint Backlog issues are assigned to the Milestone
- [ ] All "In Progress" issues are assigned to you (mohamedhekal)
- [ ] Burndown chart screenshot taken
- [ ] Requirements 9 and 10 have technical debt labels

