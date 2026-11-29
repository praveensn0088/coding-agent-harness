
# Bug Fixing Skill

## Purpose
Systematically investigate, fix, and validate software bugs.

## When to use
Use this skill when the user reports:
- Incorrect application behavior
- Runtime exceptions
- Failed unit tests
- Unexpected output
- Regression defects

## Workflow

### Step 1: Understand the issue
- Read the bug description.
- Identify expected and actual behavior.
- Identify relevant modules.

### Step 2: Investigate
- Search the codebase for relevant functions and classes.
- Read the implementation and related tests.
- Identify the likely root cause.
- Do not modify code before understanding the issue.

### Step 3: Plan
- Explain the root cause.
- Identify the smallest appropriate change.
- Identify tests needed to validate the fix.

### Step 4: Implement
- Modify only relevant files.
- Follow AGENTS.md instructions.
- Avoid unrelated refactoring.

### Step 5: Validate
- Run relevant unit tests.
- Run the full test suite when appropriate.
- Inspect failures and correct the implementation.

### Step 6: Report
Provide:
- Root cause
- Files modified
- Changes implemented
- Tests executed
- Test results
- Remaining risks or limitations

## Constraints
- Never claim tests passed without executing them.
- Do not overwrite files without permission.
- Do not modify unrelated modules.
- Ask for clarification when expected behavior is unclear.
