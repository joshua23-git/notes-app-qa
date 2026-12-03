# Notes App: Test Plan, Manual Testing and API Testing

A QA portfolio project covering manual testing, defect reporting, API testing and UI automation.

## What is inside
| Folder | Contents |
|---|---|
| `notes-app/` | The Notes App under test (single HTML file, runs in any browser) |
| `docs/TEST_PLAN.md` | Scope, approach, environment, entry/exit criteria, risks |
| `docs/LEARNING_GUIDE.md` | Step-by-step guide to doing and explaining each part |
| `test-cases/` | `Notes_App_Test_Cases.xlsx`: 25 test cases, summary dashboard, bug log |
| `bug-reports/` | Bug report template and CSV log (Jira issues are linked by key) |
| `postman/` | Postman collection against JSONPlaceholder (GET, POST, PUT, DELETE + assertions) |
| `selenium/` | Selenium + pytest login-flow tests against the-internet.herokuapp.com |

## Test coverage
Create, edit, delete, search, categories, reminders and dark mode, with positive, negative and boundary cases (empty note, whitespace title, 100/101-character title, 5000/5001-character body, special characters, unicode).

## How to run
**Manual:** open `notes-app/index.html` in Chrome, then follow `test-cases/Notes_App_Test_Cases.xlsx`.

**Postman:** import the collection from `postman/`, click Run collection.

**Selenium:**
```
cd selenium
pip install -r requirements.txt
pytest test_login.py -v
```

## Results
- Test cases executed: 25 / 25
- Passed: __  Failed: __   (use your real counts from the Summary sheet)
- Bugs logged in Jira: __  (write 0 if none, with a note: "No defects found")
- Postman: 7 requests, all assertions passed
- Selenium: 4 / 4 tests passed

## Tools
Chrome, Excel, Jira, Postman, Python, Selenium, pytest, Git/GitHub.
