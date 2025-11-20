# Manual UI Test Procedures

## Prerequisites
1. Start the application: `cd src/todo-app && source venv/bin/activate && python app.py`
2. Open browser to http://localhost:5000

## Test Case 1: Add Task
**Steps:**
1. Locate the task input field
2. Enter "Buy groceries" in the input field
3. Click the "Add" button
4. Observe the task list

**Expected Results:**
- Task "Buy groceries" appears in the task list
- Input field is cleared
- Task shows as incomplete (unchecked)

## Test Case 2: View Tasks
**Steps:**
1. Add three tasks: "Task 1", "Task 2", "Task 3"
2. Observe the task list display

**Expected Results:**
- All three tasks are visible
- Tasks display their text content
- Each task shows completion status
- Tasks appear in order added

## Test Case 3: Mark Task Complete
**Steps:**
1. Add task "Complete this task"
2. Click the checkbox or complete button for the task
3. Observe the task appearance

**Expected Results:**
- Task is marked as complete
- Visual distinction from incomplete tasks (strikethrough, different color, etc.)
- Completion status persists on page

## Test Case 4: Mark Task Incomplete
**Steps:**
1. Add task "Toggle task"
2. Mark the task as complete
3. Click the checkbox or complete button again

**Expected Results:**
- Task returns to incomplete state
- Visual styling reverts to incomplete appearance

## Test Case 5: Delete Task
**Steps:**
1. Add task "Delete me"
2. Click the "Delete" button for the task
3. Observe the task list

**Expected Results:**
- Task is immediately removed from list
- No error messages appear
- Other tasks remain unaffected

## Test Case 6: Empty Input Validation
**Steps:**
1. Leave input field empty
2. Click "Add" button
3. Enter only spaces "   " in input field
4. Click "Add" button

**Expected Results:**
- No empty tasks are added to the list
- Application handles gracefully without errors

## Test Case 7: Multiple Operations
**Steps:**
1. Add tasks "Task A", "Task B", "Task C"
2. Mark "Task B" as complete
3. Delete "Task A"
4. Add "Task D"
5. Mark "Task D" as complete
6. Delete "Task B"

**Expected Results:**
- All operations execute successfully
- Final state shows "Task C" (incomplete) and "Task D" (complete)
- UI updates immediately after each action

## Test Case 8: Special Characters
**Steps:**
1. Add task with special characters: "Task with 'quotes' & symbols!"
2. Add task with unicode: "测试 🎉"

**Expected Results:**
- Tasks display correctly with all characters
- No encoding errors or display issues

## Test Case 9: Long Task Text
**Steps:**
1. Enter a very long task (200+ characters)
2. Click "Add" button

**Expected Results:**
- Task is added successfully
- Text displays properly (wrapped or scrollable)
- UI layout remains intact

## Test Case 10: Browser Refresh
**Steps:**
1. Add several tasks
2. Mark some as complete
3. Refresh the browser page

**Expected Results:**
- Check if tasks persist (based on implementation)
- Application loads without errors
