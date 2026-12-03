# Test Plan: Notes App

## 1. Objective
Verify that the Notes App (create, edit, delete, search, categories, reminders, dark mode) works as specified, and practise manual, API and automated testing.

## 2. Scope
**In scope:** create, edit, delete, search, category assign/filter, reminders, dark mode, input validation (empty, long, special characters).
**Out of scope:** performance and load testing, security penetration testing, mobile devices, multi-user sync (the app is single-user, stored in the browser).

## 3. Application under test
`notes-app/index.html`, a single-page app that stores notes in the browser's localStorage.

| Rule | Value |
|---|---|
| Title | Required, max 100 characters |
| Body | Optional, max 5000 characters |
| Categories | Personal, Work, Ideas |
| Reminder | Optional; must be a future date/time; toast shown when time passes |
| Delete | Asks for confirmation |
| Dark mode | Toggle button; choice saved across refresh |

## 4. Test approach
| Type | Tool | Deliverable |
|---|---|---|
| Manual functional testing | Browser (Chrome) | `test-cases/Notes_App_Test_Cases.xlsx` |
| Defect tracking | Jira (free plan) | `bug-reports/` + Jira project |
| API testing | Postman, JSONPlaceholder | `postman/` collection |
| UI automation | Selenium + pytest, the-internet.herokuapp.com | `selenium/test_login.py` |

Test design techniques used: equivalence partitioning, boundary value analysis (100/101 title, 5000/5001 body), positive and negative testing, error guessing (special characters, whitespace).

## 5. Environment
- Chrome (latest), Windows or macOS
- Python 3.10+, pytest, Selenium 4
- Postman desktop or web
- Free Jira Cloud account

## 6. Entry and exit criteria
**Entry:** app opens in the browser; test cases reviewed.
**Exit:** all 25 test cases executed; every failure logged in Jira; Postman collection and Selenium tests run; summary sheet updated.

## 7. Defect handling
Severity: Critical, Major, Minor, Trivial. Lifecycle: Open, In Progress, Fixed, Retested, Closed. See `bug-reports/BUG_REPORT_TEMPLATE.md`.

## 8. Deliverables
Test-case workbook, bug reports, Postman collection, Selenium script, this plan, README.

## 9. Risks
- Browser localStorage can be cleared, losing test data; re-create notes before each run.
- Reminder test needs real waiting time (a couple of minutes).
- Public practice sites can be down or change; re-check the site if Selenium tests fail unexpectedly.
