# HANDS-ON 2: SDLC vs TDLC — V-Model & Agile QA Integration

---

## Task 1: V-Model Mapping

### 9. V-Model Diagram

Development Life Cycle (SDLC)                Testing Life Cycle (TDLC)
=============================                =========================

Requirements Analysis ----------------------> Acceptance Testing
        |                                           ^
        v                                           |
  System Design -----------------------------> System Testing
        |                                           ^
        v                                           |
Architecture Design ------------------------> Integration Testing
        |                                           ^
        v                                           |
  Module Design -----------------------------> Unit Testing
        |                                           ^
        v                                           |
        +-------------> [ Coding ] <----------------+

---

### 10. Test Artifacts Produced Per SDLC Phase

1. Requirements Analysis Phase:
   Artifact: Acceptance Test Plan & User Acceptance Test Cases (defines business validation criteria).

2. System Design Phase:
   Artifact: System Test Plan & System Test Cases (defines end-to-end system validation workflows).

3. Architecture Design Phase:
   Artifact: Integration Test Plan & API Interface Test Cases (defines component interaction rules).

4. Module Design Phase:
   Artifact: Unit Test Suite & Component Test Specs (defines internal function boundary specs).

---

### 11. Entry & Exit Criteria for Testing Levels

Level 1: Unit Testing
Entry Criteria: Module design finalized; source code compiled without syntax errors; unit test framework configured.
Exit Criteria: 100% unit tests pass; code coverage meets target (at least 80%); static analysis clean.

Level 2: Integration Testing
Entry Criteria: All individual units passed unit testing; API contracts specified; test environment database initialized.
Exit Criteria: All integration test cases executed; inter-module data flow verified; zero critical or high integration bugs open.

Level 3: System Testing
Entry Criteria: Integration testing completed; build deployed to staging environment; system test plan signed off.
Exit Criteria: 100% system test scripts executed; at least 95% pass rate; zero P1 or P2 defects open; performance SLAs met.

Level 4: Acceptance Testing (UAT)
Entry Criteria: System testing completed and passed; UAT environment mirrored to production; release notes generated.
Exit Criteria: Business stakeholders sign off on UAT scenarios; user documentation updated; release approved.

---

### 12. Early QA Engagement Points in Course Management API

1. Requirements Review (Left Side - Requirements Phase):
   QA reviews business requirements before coding begins. Identifying ambiguities in rules like "What happens if a course code is re-used?" prevents architecture defects early when fixes cost almost nothing.

2. API Architecture Contract Review (Left Side - Architecture Phase):
   QA reviews OpenAPI or Swagger specs and database schema relationships before development. Ensuring correct HTTP status codes, error payloads, and data formats are agreed upon in advance prevents integration rework.

---

## Task 2: Agile QA and Shift-Left Testing

### 13. Problems with Traditional Waterfall Testing

1. Late Defect Discovery: Testing occurs at the very end. Finding major architectural defects in POST /api/courses/ right before release requires expensive rework and delays deployment.

2. Compressed QA Timelines: When development overruns its schedule, the testing window is squeezed, forcing rushed testing or reduced test coverage.

3. High Defect Fix Cost: Fixing a database constraint bug during final testing costs up to 10x to 100x more than catching it during initial design or unit testing.

---

### 14. QA Role in Agile Ceremonies

Sprint Planning: QA reviews user stories, defines Acceptance Criteria in Given-When-Then format, points test effort, and ensures stories meet the Definition of Ready.

Daily Standup: QA shares daily testing progress, highlights blockers like test environment down or missing test data, and coordinates with developers on newly delivered builds.

Sprint Review / Demo: QA validates finished features during demos and assists in confirming that the delivered product increments satisfy the Definition of Done.

Retrospective: QA brings up process bottlenecks like flaky test environments or ambiguous requirements and suggests actionable sprint process improvements.

---

### 15. Shift-Left Practices Applied to Course Management API

a) Reviewing Requirements for Testability:
QA examines story: "Allow course updates". QA asks: "Can an archived course be updated? What error code is returned if course ID does not exist?" Clarifying edge cases upfront avoids missing features.

b) Writing Test Cases Before Code (TDD / BDD):
QA and developers collaborate on Gherkin scenarios prior to coding. Developers write code to pass the predetermined test specifications.

c) Static Code Analysis:
Integrating linters like flake8 or pylint and security analyzers like Bandit into CI pipelines to catch code bugs, type mismatches, and vulnerability risks during git push.

d) API Contract Testing:
Using contract testing frameworks like Pact or Schema Validation to verify API request and response structures against OpenAPI specs before backend and frontend integration completes.

---

### 16. Acceptance Criteria in Given-When-Then (Gherkin) Format

User Story: As a college admin, I want to create a new course, so that students can enroll in it.

Feature: Create New Course

  Scenario: Successfully create a new course (Happy Path)
    Given the college admin is logged in with valid authorization credentials
    And a department with ID 1 exists in the database
    When the admin submits a request to POST "/api/courses/" with code "CS101", name "Computer Science", department_id 1, credits 4
    Then the response status code should be 201 Created
    And the response body should contain the newly generated course ID and details matching the request.

  Scenario: Attempt to create a course with duplicate course code
    Given a course with code "CS101" already exists in the course database
    When the admin submits a request to POST "/api/courses/" with code "CS101", name "Intro to CS", department_id 1, credits 3
    Then the response status code should be 409 Conflict
    And the response body should contain error message "Course code CS101 already exists".

  Scenario: Attempt to create a course with missing required fields
    Given the college admin is logged in
    When the admin submits a request to POST "/api/courses/" with code "CS102" and department_id 1 but missing mandatory name field
    Then the response status code should be 400 Bad Request
    And the response body should contain validation error "'name' field is required".
