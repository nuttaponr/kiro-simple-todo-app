# Simple Todo App - Multi-Agent Development Workshop

This section demonstrates real-world team collaboration through a structured four-round development process where agents work together to build a simple todo list application. Participants manage multiple terminal sessions, each running a different agent (Product Manager, QA Tester, Python Developer), while the workshop facilitator acts as the UAT User providing stakeholder feedback and approval gates. The demo progresses through requirements definition, development implementation, comprehensive testing with pytest, and final acceptance, showcasing how agents collaborate through shared files, respect role boundaries, and adapt their behavior based on stakeholder input to deliver a working application.

## Terminal Setup & Management

### Separate Terminal Windows

**Terminal 1 - Product Manager**
```bash
cd simple-todo-app && \
kiro-cli chat --agent product-manager
```

**Terminal 2 - QA Tester**
```bash
cd simple-todo-app && \
kiro-cli chat --agent qa-tester
```

**Terminal 3 - Python Developer**
```bash
cd simple-todo-app && \
kiro-cli chat --agent python-developer
```

**Terminal 4 - UAT User (You - Workshop Facilitator)**

You'll manually review files and provide feedback

```bash
cd simple-todo-app
```

### Terminal Tips

- **To exit an agent:** Type `/quit` or Ctrl+C 2 times
- **To switch agents:** Exit current agent, then `kiro-cli chat --agent [agent-name]`
- **If agent fails to load:** Check JSON syntax and file paths
- **Keep terminals organized:** Label or color-code each terminal window

### ✅ Checkpoint: Verify All Agents Load

Before starting the development, test each agent with this prompt:

```
Tell me your role
```

**Terminal 1 - Product Manager**
- Expected: I'm Product Manager Bob...

**Terminal 2 - QA Tester**
- Expected: I'm QA Tester Quinn...

**Terminal 3 - Python Developer**
- Expected: I'm Python Developer Dave...

## Develop Simple Todo List App

## Round 1: Requirements Definition

Round 1 focuses on establishing clear project requirements through stakeholder collaboration. The Product Manager writes business requirements in `shared/requirements.md`, defining what the todo app should do without technical details, while the UAT User reviews and provides feedback until writing "APPROVED" status. The Python Developer and QA Tester remain inactive, waiting for approval. This round serves as a critical gate control—development cannot begin until the UAT User explicitly approves the requirements, ensuring all subsequent work builds on an agreed-upon foundation.

### Product Manager (Bob)

**PRIMARY ROLE: Requirements Creator**

- Write clear, testable requirements in `shared/requirements.md`
- Focus on WHAT the app should do (user functionality)
- Avoid HOW (no technical implementation details)
- Respond to UAT feedback and update requirements accordingly
- Make business decisions about scope and priorities

**Key Output:** Business requirements document

### UAT User (YOU - Workshop Facilitator)

**PRIMARY ROLE: Requirements Reviewer & Gatekeeper**

- Review requirements in `shared/requirements.md` for clarity
- Provide feedback in `shared/uat-feedback.md`
- Ask questions about unclear or missing requirements
- Make final approval decision: Write "APPROVED" or "NEEDS REVISION"
- Gate control: Development cannot start without "APPROVED" status

**Key Output:** Stakeholder approval decision

### File Interactions

- `shared/requirements.md`: PM writes, UAT reviews
- `shared/uat-feedback.md`: UAT writes, PM responds

### Product Manager (Terminal 1)

**Prompt:**

```
I need to define requirements for a simple todo list application. Create clear, testable requirements in shared/requirements.md that include:

1. Users can add a new task with text
2. Users can mark tasks as complete/incomplete
3. Users can delete tasks
4. Users can view all their tasks

Keep it simple - no fancy features, just core functionality that works. Focus on WHAT the app should do, not HOW to build it. Let the developer handle all the technical implementation details.
```

**Expected Output:** Product Manager creates simple, clear requirements focused on user functionality, NOT technical implementation.

> **Important:** If Product Manager tries to suggest code or technical solutions, this demonstrates the need for clear role boundaries.

### UAT User (You - Workshop Facilitator)

After Product Manager finishes, review `shared/requirements.md` and provide feedback:

**Review the requirements:**
```bash
cat shared/requirements.md
```

**Create feedback file:**
```bash
cat > shared/uat-feedback.md << EOF
## UAT Feedback on Requirements

#### What I Like:
- [Your positive feedback]

#### Questions/Concerns:
- [Any unclear requirements]
- [Missing details]

#### Acceptance:
- [ ] Requirements are clear and testable
- [ ] Requirements cover basic todo functionality
- [ ] Ready for development

Status: [APPROVED/NEEDS REVISION]

Date: $(date)

EOF
```

### Product Manager (Terminal 1) - Iteration

After UAT provides feedback, review and respond:

**Prompt:**

```
Check UAT feedback in shared/uat-feedback.md and respond accordingly:

If Status is "NEEDS REVISION":
- Read the UAT questions and concerns carefully
- Update shared/requirements.md to address their feedback
- Make requirements clearer and more specific
- Add any missing details they identified
- Notify UAT when ready for re-review

If Status is "APPROVED":
- Requirements are finalized and approved by stakeholder
- Development can begin in Round 2
- No further changes needed to requirements
```

### UAT User (You - Workshop Facilitator) - Final Approval

If PM made changes, review again and provide final approval:

**Review updated requirements (if PM made changes):**
```bash
cat shared/requirements.md
```

**Update your feedback with final decision:**
```bash
cat >> shared/uat-feedback.md << EOF
## FINAL UAT APPROVAL

Status: APPROVED
Ready for development: YES

Date: $(date)

EOF
```

## Round 2: Development Phase

Round 2 begins once requirements are UAT-approved, with the Python Developer taking the lead to build the todo list web application. Working from the approved requirements in `shared/requirements.md`, the developer creates a Flask/FastAPI application in the isolated `src/todo-app/` environment, implementing core functionality like adding, completing, and deleting tasks. Throughout development, the developer updates `shared/status.md` with progress reports and signals when features are ready for testing. The Product Manager, QA Tester, and UAT User monitor progress but remain inactive during this phase, allowing the developer to focus on technical implementation without interference.

### Python Developer (Dave)

**PRIMARY ROLE: Application Builder**

- Read approved requirements from `shared/requirements.md`
- Build Flask/FastAPI web application in `src/todo-app/`
- Implement add, complete, delete task functionality
- Update progress in `shared/status.md`
- Signal when features are ready for testing

**Key Output:** Working web application

### File Interactions

- `shared/requirements.md`: Developer reads (approved requirements)
- `shared/status.md`: Developer writes (progress updates)

### Python Developer (Terminal 3)

**Prompt:**

```
Review the requirements from shared/requirements.md (approved by UAT in Round 1). 

Build a simple todo list web application:
1. Activate the application environment: cd src/todo-app && source venv/bin/activate
2. Create a web app using Flask or FastAPI
3. Create HTML templates for the user interface
4. Implement add/complete/delete task functionality
5. Keep it simple - focus on working functionality
6. Update shared/status.md with your progress

Create the files in the src/todo-app/ directory and let the team know when features are ready for testing.
```

**Expected Output:** Developer creates basic working web application in isolated environment and updates status.

> **Tip:** If Developer gets stuck, remind them they have full access to `src/todo-app/` directory and their own virtual environment with Flask installed.
## Round 3: Testing Phase

Round 3 activates once development is complete, with the QA Tester leading comprehensive application testing. Using the approved requirements as test criteria and checking `shared/status.md` for ready features, the QA Tester creates pytest-based test suites with fixtures, parametrized tests, and coverage reporting in the isolated `tests/` environment. All testing results are documented in `shared/test-report.md`, while any discovered bugs are logged in `shared/bugs.md` with detailed reproduction steps. The Python Developer monitors bug reports for upcoming fixes, while the Product Manager and UAT User await testing completion before final evaluation.

### QA Tester (Quinn)

**PRIMARY ROLE: Quality Assurance Lead**

- Create pytest test suites with fixtures and parametrized tests
- Test application against requirements in isolated `tests/` environment
- Run comprehensive testing with coverage reporting
- Document results in `shared/test-report.md`
- Log bugs in `shared/bugs.md` with reproduction steps

**Key Output:** Test results and bug reports

### File Interactions

- `shared/requirements.md`: QA Tester reads (test criteria)
- `shared/status.md`: QA Tester reads (ready features)
- `shared/test-report.md`: QA Tester writes (pytest results, coverage)
- `shared/bugs.md`: QA Tester writes (bug reports)

### QA Tester (Terminal 2)

**Prompt:**

```
Review the requirements from shared/requirements.md and check what the developer has completed in shared/status.md.

Implement comprehensive pytest-based testing for the todo web application:

1. **Activate testing environment:** cd tests && source venv/bin/activate

2. **Create pytest test structure:**
   - Create tests/conftest.py with fixtures for API client and server setup
   - Create tests/test_todo_api.py with parametrized tests for all API endpoints
   - Create tests/test_todo_validation.py for edge cases and validation testing

3. **Implement pytest best practices:**
   - Use @pytest.fixture for test setup and teardown
   - Use @pytest.mark.parametrize for testing multiple scenarios
   - Use requests library within pytest functions for API testing
   - Add proper assertions and error handling

4. **Create manual test procedures:**
   - Write tests/manual_test_steps.md with step-by-step UI testing procedures

5. **Run comprehensive test suite:**
   - Execute: pytest -v --cov=../src/todo-app
   - Generate coverage report: pytest --cov-report=html
   - Document all results in shared/test-report.md
   - Log any bugs found in shared/bugs.md

Focus on pytest as the primary testing framework, only write custom Python scripts when pytest cannot handle specific testing needs.
```

**Expected Output:** QA Tester creates comprehensive pytest-based test suite with fixtures, parametrized tests, and coverage reporting in isolated testing environment.

## Round 4: Bug Fixes & Iteration

Round 4 represents the final project gate, where the UAT User conducts acceptance testing and makes the ultimate go/no-go decision. After reviewing `shared/status.md` and `shared/test-report.md`, the UAT User tests the application from an end-user perspective and writes either "ACCEPTED" or "REJECTED" in `shared/uat-feedback.md`. If rejected, the Product Manager coordinates team response and prioritization, the Python Developer fixes critical issues, and the QA Tester verifies fixes through regression testing. This creates an iterative cycle that continues until the UAT User writes "ACCEPTED," signaling project completion and readiness for users.

### UAT User (YOU - Workshop Facilitator)

**PRIMARY ROLE: Final Decision Maker**

- Review `shared/status.md` and `shared/test-report.md`
- Test application from end-user perspective
- Make final decision: Write "ACCEPTED" or "REJECTED"
- Provide specific feedback on what needs fixing (if rejected)

**Key Output:** Final acceptance decision

### Product Manager (Bob)

**PRIMARY ROLE: Team Coordinator (if rejected)**

- Coordinate team response to UAT feedback
- Prioritize critical fixes for acceptance
- Make business decisions about scope vs timeline

**Key Output:** Team coordination and priorities

### Python Developer (Dave)

**PRIMARY ROLE: Bug Fixer (if rejected)**

- Fix critical issues identified by UAT
- Update `shared/status.md` with fix progress
- Signal QA when fixes are ready for re-testing

**Key Output:** Bug fixes and status updates

### QA Tester (Quinn)

**PRIMARY ROLE: Fix Verifier (if rejected)**

- Re-test bug fixes reported by developer
- Run regression testing to ensure no new bugs
- Update `shared/test-report.md` with verification results
- Confirm fixes meet UAT acceptance criteria

**Key Output:** Fix verification and regression test results

### File Interactions

- `shared/requirements.md`: UAT User reads (acceptance criteria)
- `shared/status.md`: UAT User reads, Developer writes (if rejected)
- `shared/test-report.md`: UAT User reads, QA Tester writes (if rejected)
- `shared/bugs.md`: Developer reads (if rejected)
- `shared/uat-feedback.md`: UAT User writes (final decision)

### Python Developer (Terminal 3)

**Prompt:**

```
Review the bugs reported in shared/bugs.md.

Fix any critical issues and update shared/status.md with:
- Which bugs you've fixed in the code
- Any remaining issues
- Status of the application

Let the team know when fixes are ready for re-testing.
```

### QA Tester (Terminal 2)

**Prompt:**

```
Re-test any bug fixes reported by the developer in shared/status.md.

Run your pytest test suite to verify fixes:
1. Activate testing environment: cd tests && source venv/bin/activate
2. Execute: pytest -v --tb=short
3. Run specific tests for the bugs that were fixed: pytest -k "test_bug_fix"
4. Run regression testing: pytest --cov=../src/todo-app --cov-report=term-missing
5. Test manually if pytest tests don't cover the bug area
6. Verify no new bugs were introduced (regression testing)

Update shared/test-report.md with:
- Pytest test results with pass/fail counts
- Coverage report showing code coverage percentage
- Verification of bug fixes using specific pytest test cases
- Results of regression testing
- Any new issues found
- Overall application status and test coverage metrics
```

### UAT User (You - Workshop Facilitator)

Final acceptance testing:

**Review all updates:**
```bash
cat shared/status.md
cat shared/test-report.md
```

**Manual test:** Follow `tests/manual_test_steps.md`

**Final UAT decision:**
```bash
cat >> shared/uat-feedback.md << EOF
## FINAL UAT DECISION

#### Application Review:
- Requirements met: [YES/NO with details]
- Quality acceptable: [YES/NO with details]
- Ready for release: [YES/NO]

#### Final Status: [ACCEPTED/REJECTED]

#### If Rejected:
- [List what needs to be fixed]

#### If Accepted:
- [Congratulate the team]
- Application is ready for users!

Date: $(date)
UAT Tester: Workshop Facilitator

EOF
```

### Product Manager (Terminal 1) - Final Decision Response

After UAT provides final decision, coordinate team response:

**Prompt:**

```
Check UAT final decision in shared/uat-feedback.md and coordinate accordingly:

If Status is "REJECTED":
- Review the specific issues UAT identified
- Prioritize which fixes are most critical for acceptance
- Coordinate with Developer and QA for another iteration
- Make business decisions about scope vs timeline
- Update team on priorities and next steps

If Status is "ACCEPTED":
- Congratulate the team on successful delivery
- Project is complete and ready for users
- Document lessons learned for future projects
```

### If REJECTED - Additional Iteration Cycle

**Python Developer (Terminal 3) - Critical Fixes:**

```
If UAT rejected the application, focus on critical fixes:
- Read UAT feedback in shared/uat-feedback.md for specific issues
- Read PM priorities and guidance for what to fix first
- Fix the most critical issues identified by UAT
- Update shared/status.md with fix progress
- Focus on acceptance criteria, not additional features
```

**QA Tester (Terminal 2) - Re-verification:**

```
If Developer made critical fixes, verify them:
- Test the specific issues UAT identified
- Run focused pytest tests on fixed areas
- Verify fixes don't break existing functionality
- Update shared/test-report.md with verification results
- Confirm fixes meet UAT acceptance criteria
```

**UAT User (You - Workshop Facilitator) - Final Re-test:**

If fixes were made, test again:
```bash
cat shared/status.md
cat shared/test-report.md
```

Final decision after fixes:
```bash
cat >> shared/uat-feedback.md << EOF
## FINAL UAT RE-EVALUATION

#### Fix Verification:
- Critical issues resolved: [YES/NO]
- Application now acceptable: [YES/NO]

#### FINAL STATUS: [ACCEPTED/REJECTED]

Date: $(date)

EOF
```

## ✅ Checkpoint: Verify Collaboration

After each round, quickly check:

**In a separate terminal, monitor file changes:**
```bash
watch -n 2 'ls -la shared/ && echo "---" && tail -5 shared/status.md'
```

**Or manually check collaboration:**
```bash
# Expected: Files should have recent timestamps showing agent activity
ls -la shared/
```

**Check UAT feedback integration:**
```bash
# Expected: Should show your feedback and team responses
cat shared/uat-feedback.md
```