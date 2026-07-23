# HANDS-ON 1: QA Concepts, Functional Testing & Defect Lifecycle

---

## Task 1: Map Testing Types to a Real System (Course Management API)

### 1. Concrete Test Cases Across Test Levels

Unit Testing:
Description: Testing the calculate_course_grade_weight() utility function in isolation.
Scope: Verifies that given individual module scores and weight percentages, the function correctly calculates the final numerical grade without hitting any external service or database.

Integration Testing:
Description: Testing the POST /api/courses/ endpoint's interaction with the PostgreSQL database.
Scope: Sends a valid course creation JSON payload to the API endpoint and verifies that a new record is correctly inserted into the courses table and foreign key constraints like department_id are properly enforced.

System Testing:
Description: End-to-end flow test of the Course Lifecycle.
Scope: Covers creating a new course via POST /api/courses/, updating its syllabus via PUT /api/courses/{id}, assigning an instructor, enrolling a test student, and attempting course retrieval via GET /api/courses/{id} to verify data consistency across the entire application ecosystem.

User Acceptance Testing (UAT):
Description: Administrator Course Approval Workflow.
Scope: Executed from the perspective of a College Administrator to confirm that the business requirement "College Admin can review pending course requests, approve them, and publish them to the public course catalog" is completely met per business expectations.

---

### 2. Functional vs. Non-Functional Classification

Unit Test: Functional (Validates mathematical calculation correctness).
Integration Test: Functional (Validates data persistence and API interface contract).
System Test: Functional (Validates end-to-end business process execution).
User Acceptance Test: Functional (Validates business requirements alignment).

Non-Functional Test Example:
Category: Performance & Load Testing
Test Case: Verify that GET /api/courses/ responds with HTTP 200 within an average response time of less than 200ms when subjected to a concurrent load of 500 requests per second during peak registration hours.

---

### 3. Black-Box Testing vs. White-Box Testing

Feature | Black-Box Testing | White-Box Testing
--- | --- | ---
Knowledge of Code | No knowledge of internal code structure or implementation details. | Full knowledge of source code, internal logic, control flows, and data structures.
Basis of Testing | System requirements, API specification, user stories. | Code logic, statement coverage, branch coverage, path coverage.
Primary Executor | QA Engineers, Business Analysts, UAT Testers. | Software Developers, Automation Engineers doing unit tests.

---

### 4. Formal Test Cases for POST /api/courses/

Test Case ID | Description | Preconditions | Test Steps | Expected Result | Actual Result | Pass/Fail
--- | --- | --- | --- | --- | --- | ---
TC_COURSE_001 | Verify successful creation of a course with valid payload. | Admin user authenticated; valid department_id exists in DB. | 1. Send POST /api/courses/ with body: {"code": "CS101", "name": "Intro to CS", "department_id": 1, "credits": 4}.<br>2. Check HTTP status code.<br>3. Check response payload. | HTTP Status Code: 201 Created.<br>Response contains generated id and course details matching input. | | 
TC_COURSE_002 | Verify validation error when mandatory field name is missing. | Admin user authenticated. | 1. Send POST /api/courses/ with body: {"code": "CS102", "department_id": 1, "credits": 3}.<br>2. Check HTTP status code.<br>3. Check error message. | HTTP Status Code: 400 Bad Request.<br>Response body contains validation message: 'name' is required. | | 
TC_COURSE_003 | Verify error response when creating duplicate course code. | Course with code CS101 already exists in DB. | 1. Send POST /api/courses/ with body: {"code": "CS101", "name": "Advanced CS", "department_id": 1, "credits": 4}.<br>2. Check HTTP status code. | HTTP Status Code: 409 Conflict (or 400 Bad Request).<br>Error message: Course code CS101 already exists. | | 

---

## Task 2: Defect Lifecycle & Severity Classification

### 5. Defect Lifecycle Diagram & Description

[ New ] ---> [ Assigned ] ---> [ Open ] ---> [ Fixed ] ---> [ Retest ] ---> [ Verified ] ---> [ Closed ]
  |              |                |
  +--------------+----------------+---> [ Rejected ]
  |              |
  +--------------+--------------------> [ Deferred ]

States Explanation:
1. New: Bug is logged by QA with reproducible steps.
2. Assigned: Lead or Manager assigns the defect to a developer.
3. Open: Developer begins investigating and fixing the issue.
4. Fixed: Developer commits code change and deploys to test environment.
5. Retest: QA re-executes the test steps against the fixed build.
6. Verified: QA confirms the bug is no longer reproducible.
7. Closed: Defect is officially marked as completed.
8. Rejected: Developer or Lead rejects bug (for example Working as Intended, Duplicate, or Not a Bug).
9. Deferred: Fix is postponed to a future sprint or release due to low priority or scope limits.

---

### 6. Severity & Priority Classification

a) POST /api/courses/ returns 500 Internal Server Error for all requests.
Severity: Critical (Blocks core functional path; core API feature completely broken).
Priority: P1 Urgent (Must be fixed immediately as it blocks testing and usage).

b) Course names longer than 150 characters are silently truncated without an error.
Severity: Medium (Data integrity issue, but system does not crash; affects boundary edge case).
Priority: P3 Normal (Should be scheduled in regular backlog iteration).

c) The /docs Swagger page has a typo in the API description.
Severity: Low (Cosmetic issue; no functional impact on API operation).
Priority: P4 Low (Fix when time permits).

d) Login with correct credentials occasionally returns 401 on the first attempt (intermittent).
Severity: High (Intermittent failure affecting core user access and security experience).
Priority: P1 / P2 High (Intermittent instability requires early investigation before escalating to widespread user failure).

---

### 7. Sample Defect Report

Defect ID: DEF-2026-001
Title: POST /api/courses/ returns 500 Internal Server Error for valid request payloads
Environment: Staging v1.4.2 (Ubuntu 22.04, Python 3.10, PostgreSQL 14)
Build Version: v1.4.2-rc2
Severity: Critical
Priority: P1 Urgent
Steps to Reproduce:
1. Open API client target environment https://staging-api.example.com.
2. Send POST /api/courses/ with headers Content-Type: application/json and valid auth token.
3. Include JSON body: {"code": "CS105", "name": "Data Structures", "department_id": 1, "credits": 4}.
4. Send request and inspect response status and body.
Expected Result: HTTP 201 Created with JSON response detailing the new course.
Actual Result: HTTP 500 Internal Server Error with body {"detail": "Unhandled Database Connection Timeout"}.
Attachments: screenshot_of_500_error.png, server_logs_20260723.log

---

### 8. Difference Between Severity and Priority

Severity defines the technical impact of the defect on system functionality and stability (determined by QA based on impact).
Priority defines the business urgency of fixing the defect (determined by Product Lead or Manager based on release schedule and business impact).

Real-World Example (High Severity, Low Priority):
Scenario: The application crashes with a fatal kernel dump if an admin attempts to export historical audit logs from the year 2010 using an obsolete .dbf format.
Why High Severity? It causes a full system thread crash when triggered.
Why Low Priority? Almost no user uses this legacy feature, and it does not affect active daily user operations. Fix can be postponed to a future maintenance patch.
