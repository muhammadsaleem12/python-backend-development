# Introduction to Backend Development & Course Project

## Course Overview

I'm beginning my journey into Python backend development through freeCodeCamp's 19-hour course, **Creating APIs with Python**.

The course focuses on building APIs using FastAPI, working with databases, implementing authentication, testing applications, and eventually deploying them to production.

The main objective is to understand how backend applications work and how different technologies come together to build a functional application.

## What Are We Building?

Throughout this course, we'll be developing a **Social Media API**.

It's a backend application that provides the functionality behind a social media platform. Users will be able to register, log in, create posts, retrieve posts, update or delete their own posts, and interact with posts through a voting/liking system.

This is primarily a backend project. We won't be building a complete visual social media website with a frontend. Instead, we'll build the API that a frontend application could communicate with.

### Planned Features

As the course progresses, the API will gain the following functionality:

1. **Posts Management (CRUD)**
   - Create new posts.
   - Retrieve all posts.
   - Retrieve an individual post.
   - Update existing posts.
   - Delete posts.

2. **Database Integration**
   - Store posts permanently in PostgreSQL.
   - Learn SQL queries and database operations.
   - Introduce SQLAlchemy for database interaction.
   - Manage database schema changes using Alembic.

3. **User Management**
   - Register new users.
   - Store user information.
   - Hash passwords before storing them.
   - Retrieve user information.

4. **Authentication & Authorization**
   - Implement login functionality.
   - Generate JWT authentication tokens.
   - Verify authenticated users.
   - Protect API endpoints.
   - Restrict users to managing their own posts.

5. **Voting / Liking System**
   - Allow users to vote on posts.
   - Prevent duplicate votes.
   - Retrieve posts with their vote counts.
   - Learn SQL joins and relationships.

6. **Testing**
   - Write automated tests using Pytest.
   - Test API endpoints.
   - Test authentication and authorization.
   - Test database operations and application behaviour.

7. **Deployment**
   - Prepare the application for production.
   - Learn Docker and Docker Compose.
   - Deploy applications on Linux servers.
   - Understand NGINX, Gunicorn, environment variables, and HTTPS.
   - Explore CI/CD using GitHub Actions.

## Technologies We'll Be Learning

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend API framework |
| PostgreSQL | Relational database |
| SQL | Database queries |
| SQLAlchemy | Object Relational Mapper (ORM) |
| Pydantic | Data validation and schemas |
| Alembic | Database migrations |
| JWT | Authentication tokens |
| Pytest | Automated testing |
| Docker | Application containerization |
| Git & GitHub | Version control |
| NGINX | Reverse proxy and web server |
| GitHub Actions | CI/CD automation |

## How the Application Works

At a high level, the application will follow this flow:

1. A client (such as Postman or a frontend application) sends an HTTP request.
2. FastAPI receives the request and routes it to the appropriate endpoint.
3. The application validates incoming data.
4. The backend performs the required operations, often interacting with PostgreSQL.
5. The API returns an appropriate HTTP response to the client.

## Learning Objectives

By completing this course, I aim to understand:

- How REST APIs work.
- How to build backend applications using FastAPI.
- How to design and interact with relational databases.
- How authentication and authorization work.
- How to structure a backend application.
- How to write automated tests.
- How to containerize and deploy an application.
- How to automate testing and deployment.

## Important Note

This project is being implemented as part of my learning journey.

I'll follow the instructor's lessons, write and understand the code myself, document important concepts, and gradually develop the application.

The intention is not just to reproduce a tutorial project, but to understand the technologies and gain the skills needed to build independent backend applications.