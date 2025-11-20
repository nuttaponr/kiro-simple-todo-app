# Bug Report - Todo Application

**Report Date:** 2025-11-20  
**Tester:** QA Tester Quinn  
**Application Version:** 1.0

---

## Bug #1: Cannot Mark Completed Tasks as Incomplete

**Severity:** CRITICAL  
**Priority:** HIGH  
**Status:** FIXED ✅ (Verified 2025-11-20 14:07)

### Description
Users cannot mark a completed task as incomplete. Once a task is marked as complete, there is no way to toggle it back to incomplete status. This violates Requirement 3 which explicitly states: "Users can mark a completed task as incomplete by clicking again."

### Steps to Reproduce
1. Start the application
2. Add a new task (e.g., "Test Task")
3. Click the "Complete" button for the task
4. Observe the task is marked as complete (strikethrough styling)
5. Attempt to click the task again to mark it as incomplete

### Expected Behavior
- A completed task should have a button or checkbox that allows toggling back to incomplete status
- Clicking the complete button/checkbox again should remove the completed status
- The visual styling should revert to the incomplete state

### Actual Behavior
- Once a task is marked as complete, the "Complete" button disappears
- There is no UI element to mark the task as incomplete
- The only option is to delete the task

### Technical Details
**File:** `src/todo-app/templates/index.html`  
**Lines:** 30-34

```html
{% if not task.completed %}
<form action="/complete/{{ task.id }}" method="POST" style="display: inline;">
    <button type="submit">Complete</button>
</form>
{% endif %}
```

**Issue:** The complete button is conditionally hidden when `task.completed` is True. There is no corresponding "Uncomplete" or toggle functionality.

**Backend:** `src/todo-app/app.py`  
The `/complete/<id>` endpoint only sets `completed = True`, with no toggle logic or separate uncomplete endpoint.

### Suggested Fix
**Option 1:** Modify the complete endpoint to toggle the status:
```python
@app.route('/complete/<int:id>', methods=['POST'])
def complete_task(id):
    for task in tasks:
        if task['id'] == id:
            task['completed'] = not task['completed']  # Toggle instead of always True
            break
    return redirect('/')
```

**Option 2:** Add a separate uncomplete endpoint and show appropriate button in UI.

### Impact
- **Requirements:** ~~Fails~~ NOW PASSES Requirement 3 - "Mark Tasks Complete/Incomplete" ✅
- **User Experience:** Users can now correctly toggle task completion status
- **Workaround:** No longer needed

### Fix Verification (Round 4)
**Developer Fix Applied:**
- Backend: Changed `task['completed'] = True` to `task['completed'] = not task['completed']`
- Frontend: Removed conditional hiding, button now always visible with dynamic label

**QA Verification:**
- ✅ Created 3 specific pytest tests for toggle functionality
- ✅ All 3 bug fix tests passed
- ✅ Regression testing: 35/35 tests passed (100%)
- ✅ Code coverage maintained at 97%
- ✅ Manual verification: UI correctly shows "Complete"/"Incomplete" button labels
- ✅ No new bugs introduced

**Test Cases:**
- `test_bug_fix_toggle_complete_to_incomplete` - PASSED
- `test_bug_fix_multiple_toggles` - PASSED
- `test_bug_fix_toggle_preserves_task` - PASSED

---

### Impact
- **Requirements:** Fails Requirement 3 - "Mark Tasks Complete/Incomplete"
- **User Experience:** Users cannot correct mistakes or reopen completed tasks
- **Workaround:** Users must delete and re-add tasks to mark them as incomplete

### Test Case
**File:** Manual test required (not covered by automated tests)  
**Procedure:** See `tests/manual_test_steps.md` - Test Case 4

---

## Summary
**Total Bugs:** 1  
**Critical:** 0 (1 fixed)  
**High:** 0  
**Medium:** 0  
**Low:** 0

**Status:** All bugs resolved ✅  
**Recommendation:** Application approved for UAT
