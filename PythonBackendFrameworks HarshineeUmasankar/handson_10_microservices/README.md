# Course Management Microservices

| Service Name | Responsibility | Endpoints Owned | Database Owned |
|--------------|---------------|-----------------|----------------|
| Course Service | Manage departments and courses | /api/courses | courses.db |
| Student Service | Manage students and enrollments | /api/students | students.db |
| Auth Service | Registration, Login, JWT Validation | /api/auth | auth.db |
| Notification Service | Email notifications | /api/notifications | notifications.db |

## Microservice Decomposition

Each microservice owns its own database and business logic.

Course Service is responsible only for course-related operations.

Student Service is responsible only for student-related operations.

Auth Service handles authentication and authorization.

Notification Service sends email confirmations and alerts.

No service directly accesses another service's database.