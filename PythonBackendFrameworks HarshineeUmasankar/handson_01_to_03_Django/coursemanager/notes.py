'''
TASK -1
1. REQUEST - RESPONSE CYCLE

Every single interaction with a website follows the Request-Response cycle.

Example:

User opens:

    http://127.0.0.1:8000/api/courses/

The browser DOES NOT magically know what data to show.
Instead it sends an HTTP GET request to the Django server.
The request then travels through multiple layers before finally coming back
as an HTTP response.

Complete flow:

Browser
    ↓
HTTP Request
    ↓
Web Server (Development Server during local development)
    ↓
WSGI / ASGI Interface
    ↓
Django Framework
    ↓
Middleware
    ↓
URL Router (urls.py)
    ↓
View Function (views.py)
    ↓
Model (models.py)
    ↓
ORM
    ↓
Database
    ↓
ORM converts SQL result into Python Objects
    ↓
View prepares response
    ↓
HttpResponse / JsonResponse
    ↓
Middleware
    ↓
Browser receives HTTP Response



2. Middleware

Middleware is a software layer that executes during both the request-processing and response-processing phases of every HTTP transaction. It provides a mechanism for executing common functionality before a request reaches the application's business logic and after a response has been generated.
Since middleware is independent of individual views, it is commonly used to implement application-wide concerns such as authentication, authorization, security policies, session management, request logging, caching and response modification. Each middleware component receives the current request, performs its designated operation, and either forwards the request to the next middleware component or terminates the request if necessary. Once the response has been generated, the middleware components execute again in reverse order before the response is returned to the client.

Every middleware gets a chance to
• inspect the request
• modify the request
• reject the request
• inspect the response
• modify the response


Common Built-in Middleware

1) SecurityMiddleware

Adds several security protections automatically.
Examples
- HTTPS redirection
- Security headers
- Protection against common attacks

------------------------------------------------------------

2) AuthenticationMiddleware
Identifies the currently logged-in user.

Without this middleware,request.user wouldn't know who is making the request.

This middleware connects the current HTTP request with Django's authentication
system.

3. WSGI vs ASGI

The browser speaks HTTP. Django is written in Python. Something has to translate between the web server and Django.
That translator is either WSGI or ASGI.


Web Server Gateway Interface

Works synchronously. One worker generally processes one request at a time.

Suitable for

• Traditional websites
• Standard REST APIs
• CRUD applications

Examples

Django websites
Admin panels
Blog applications

This is the default interface used by Django.

Asynchronous Server Gateway Interface

Supports asynchronous programming. Multiple requests can make progress without each one blocking the others while
waiting on slow I/O operations.

Supports

• WebSockets
• Real-time chat
• Live notifications
• Streaming
• Async views

Use ASGI whenever the application needs real-time communication or async
processing.

4. MVC and Django's MVT Architecture

Model-View-Controller (MVC) is one of the most widely adopted architectural patterns in software engineering. It separates an application into three logical components in order to improve maintainability, modularity and separation of responsibilities.

The Model represents the application's data layer and is responsible for interacting with the database. The View represents the presentation layer that displays information to the user. The Controller contains the application's business logic and coordinates communication between the Model and the View.

Django follows a closely related architecture known as Model-View-Template (MVT).

The Model performs the same responsibility as in MVC by representing database entities and interacting with the database through Django's ORM.

The View receives incoming HTTP requests, executes business logic, validates input, communicates with models and generates the appropriate HTTP response. Functionally, Django's View performs responsibilities that are traditionally assigned to the Controller in MVC.

The Template represents the presentation layer responsible for rendering HTML pages that are returned to the client. Templates receive data from views and generate dynamic user interfaces by combining application data with HTML markup.

The mapping between both architectures can therefore be summarized as:

MVC Model        → Django Model
MVC View         → Django Template
MVC Controller   → Django View

Django internally manages request routing, middleware execution and view dispatching, thereby performing much of the coordination traditionally associated with the Controller component.


5. PROJECT vs APP

A Django Project represents the complete web application and contains the global configuration required to execute the application. Project-level files include settings.py for application configuration, urls.py for root URL routing, wsgi.py and asgi.py for deployment interfaces, and manage.py for executing Django management commands.

A Django App is a modular and reusable component responsible for implementing a specific business feature within the overall project. Examples of applications in a Course Management System include courses, students, departments, enrollments and authentication. Each application maintains its own models, views, URL configuration, admin configuration, migrations and tests, enabling individual features to be developed, tested and maintained independently.

This modular architecture promotes code reusability, simplifies maintenance, and allows multiple applications to coexist within a single Django project while remaining logically independent.
