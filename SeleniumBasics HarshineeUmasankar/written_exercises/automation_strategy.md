# HANDS-ON 3: Test Automation Process, Lifecycle & Framework Types

---

## Task 1: Automation Decision and Test Case Selection

### 17. 5 Criteria for Deciding to Automate

1. Repetitiveness: High execution frequency across builds and sprints.
2. Business Impact & Risk: High core business criticality.
3. Feasibility & Determinism: Deterministic inputs and outputs without random human judgment needed.
4. Time & Cost Savings: Automation saves manual execution time over multiple cycles.
5. Stability of Feature: Feature specifications and UI or API contracts are relatively stable.

Application to Scenario:
Scenario: Test that the POST /api/courses/ endpoint returns 201 with correct course data when valid input is provided.
Evaluation:
- Repetitiveness: High (Ran on every commit or PR build).
- Risk: High (Core feature of Course Management).
- Feasibility: High (API request/response is standard JSON, fast to automate).
- ROI: High (Automates repetitive smoke and regression testing).
- Stability: Stable API specification.
Decision: AUTOMATE (Ideal candidate for automated API test suite).

---

### 18. Automate vs. Manual Classification

a) Regression test for all CRUD endpoints after every code change.
Decision: Automate
Justification: Highly repetitive, deterministic, executed on every build, critical for regression prevention.

b) Exploratory testing of a new search feature.
Decision: Manual
Justification: Requires human intuition, creative thinking, and ad-hoc edge case exploration.

c) Performance test: 100 concurrent users calling GET /api/courses/.
Decision: Automate
Justification: Impossible to simulate 100 concurrent manual users manually; requires performance scripts like Locust or JMeter.

d) UI test for the login form.
Decision: Automate
Justification: Core entry point, static form elements, critical regression path.

e) Verify the API documentation (Swagger) is accurate.
Decision: Manual
Justification: Verification of readability, formatting accuracy, and clear prose descriptions is best done via manual inspection.

f) Smoke test: verify the API is reachable after deployment.
Decision: Automate
Justification: Lightweight health check required immediately after every deployment pipeline step.

---

### 19. Test Automation ROI Calculation

Given Data:
- Time to automate 1 regression test = 4 hours
- Manual execution time = 30 minutes (0.5 hours)
- Maintenance overhead = 20% of manual execution time per run after the 10th run

Calculation:
- Runs 1 to 10:
  Total Manual Cost for N runs = N x 0.5 hours.
  Total Automation Cost for 10 runs = 4.0 hours (upfront build).
  At Run 10:
    Manual Cumulative Time = 10 x 0.5 = 5.0 hours.
    Automation Cumulative Time = 4.0 hours.
  Breakeven occurs between Run 8 and Run 9 (8 x 0.5 = 4.0 hours).

- After 10th Run (Maintenance = 20% of 0.5h = 0.1h per run):
  Cumulative Manual Time at Run N (for N > 10): 0.5 x N hours.
  Cumulative Automation Time at Run N: 4.0 + 0.1 x (N - 10) hours.

Conclusion:
- Breakeven Point: The automation investment pays for itself on the 8th to 9th test execution run.
- Beyond 9 runs, automation saves 0.4 hours (24 minutes) per test execution run, yielding positive cumulative ROI.

---

### 20. Flaky Test Analysis

Definition:
A flaky test is a test that exhibits non-deterministic outcomes (passes and fails randomly) when executed under unchanged code and test conditions.

Example:
A Selenium test clicks a "Submit Course" button and immediately checks for a success alert div without waiting, failing whenever network latency delays the alert render by more than a few milliseconds.

3 Strategies to Prevent or Fix Flaky Tests:
1. Use Explicit Waits instead of Hardcoded Sleeps: Replace time.sleep() with WebDriverWait and ExpectedConditions like waiting for element visibility or clickability.
2. Ensure Test Isolation & Clean Data State: Ensure tests create their own clean isolated test data like unique course codes with UUIDs and tear down data after completion.
3. Implement Smart Retry Mechanisms with Logging: Use pytest retries alongside automatic DOM or screenshot capture on failure to diagnose intermittent issues without failing the pipeline outright.

---

## Task 2: Compare Automation Framework Types

### 21. Framework Architecture Comparison

1. Linear (Record & Playback) Framework
Description: Test steps are recorded sequentially as single monolithic scripts with hardcoded locators and test data.
Advantage: Fast setup and easy for beginners without coding experience.
Disadvantage: Extremely high maintenance; UI changes break all linear scripts.
Course Management Example: Quick one-off script recording of filling the new course form.

2. Modular Framework
Description: Application UI is broken down into reusable module functions like login() or nav_to_courses().
Advantage: Reduces code duplication and improves maintainability.
Disadvantage: Test data is still hardcoded inside module functions or test scripts.
Course Management Example: A shared helper module course_helpers.py containing create_course(driver, name, code).

3. Data-Driven Framework
Description: Separates test logic from test data stored externally in CSV, JSON, or Excel files.
Advantage: Allows running the same test script against multiple data sets.
Disadvantage: Complex test setup and data parsing logic required.
Course Management Example: Testing course creation with 50 different course code and department combinations read from test_courses.json.

4. Keyword-Driven Framework
Description: Tests are specified using high-level keywords like ClickButton, EnterText, VerifyText stored in tables or spreadsheets.
Advantage: Non-technical team members can build tests by assembling keywords.
Disadvantage: Heavy initial framework overhead to write and map keywords to Selenium actions.
Course Management Example: An Excel sheet with actions OPEN_PAGE, FILL_COURSE_FORM, CLICK_SUBMIT.

5. Hybrid Framework
Description: Combines Modular (Page Object Model), Data-Driven (external test data), and pytest fixtures with robust reporting.
Advantage: Highly scalable, maintainable, reusable, and suitable for enterprise projects.
Disadvantage: Requires initial software design setup and experienced automation engineers.
Course Management Example: Page Object Model + Pytest + JSON data files + HTML reporting.

---

### 22. Recommendation for Team Scenario

Scenario Requirements:
1. Test login with 50 user/password combinations.
2. Reuse login steps across 20 test cases.
3. Support technical & non-technical team members.

Recommended Framework: Hybrid Automation Framework (Page Object Model + Data-Driven + Pytest).

Justification:
- Page Object Model (Modular) handles requirement 2 by encapsulating login actions in LoginPage reusable across all 20 tests.
- Data-Driven (Pytest @pytest.mark.parametrize) handles requirement 1 by driving the 50 credential sets from a JSON or CSV file.
- Pytest Fixtures & Clear POM abstractions handle requirement 3 by allowing non-technical team members to read and write intuitive test functions like login_page.login(user, pwd) while technical members maintain locators and page objects.

---

### 23. Hybrid Framework Folder Structure

CourseManagement_Automation/
├── config/
│   └── config.py               # Environment URLs, timeouts, browser settings
├── data/
│   ├── test_users.json         # 50 credential test datasets
│   └── course_data.csv         # Course creation test data
├── pages/                      # Page Object Model classes
│   ├── base_page.py            # Base wrapper for Selenium WebDriver methods
│   ├── login_page.py           # Login page locators & methods
│   └── course_page.py          # Course page locators & methods
├── tests/                      # Pytest test scripts
│   ├── conftest.py             # Shared fixtures (browser initialization, failure screenshots)
│   ├── test_login.py           # Data-driven login test suite
│   └── test_courses.py         # Course management test suite
├── utils/                      # Helper utilities
│   ├── logger.py               # Custom logging utility
│   └── data_reader.py          # JSON/CSV parsing functions
└── reports/                    # Generated test reports & screenshots
    ├── report.html             # Pytest HTML execution report
    └── screenshots/            # Failure screenshots
