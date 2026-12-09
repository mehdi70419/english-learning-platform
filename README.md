# English Learning Platform – FastAPI Backend

## Project Overview

An English Learning Platform backend developed using Python and FastAPI.

The application provides backend functionality for managing English-learning resources, user accounts, study activities, quizzes, progress reports, and free discussion sessions.

This is an independently developed personal project.

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy 2.0
- Pydantic
- Alembic
- PyJWT
- APScheduler
- Pytest
- Docker
- Docker Compose

## Main Features

- User registration and authentication using JWT.
- Role-based authorization for administrators.
- Course and lesson management.
- Vocabulary and exercise management.
- Questions and answer options.
- User profiles and course enrollment.
- Study-session management and study-time reports.
- Quiz performance reporting.
- Discussion sessions, topic assignment, registration and voting.
- Automatic discussion-topic winner selection using APScheduler.

## Project Setup (Local Development)

### 1. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure environment variables

Create a local `.env` file by copying `.env.example`:

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure your own:

- Development database URL.
- Docker database URL (DOCKER_DB_URL).
- PostgreSQL database name, username, and password.
- Test database URL.
- JWT secret key.
- JWT signing algorithm.

Never publish your actual `.env` file.


### 4. Configure PostgreSQL

For local development and automated testing, create two databases:

- `learning_english` (development database)
- `english_learning_platform_test` (test database)

The Docker Compose configuration creates and initializes its own PostgreSQL database using the environment variables in `.env`.

Configure the corresponding database URLs in your `.env` file.


### 5. Run database migrations

Apply the database migrations to the development database:

```powershell
alembic upgrade head
```

### 6. Start the application

```powershell
uvicorn main:app --reload
```

The interactive API documentation is available at:

http://127.0.0.1:8000/docs

### 7. Running tests

Tests are written using Pytest and use a separate PostgreSQL test database.

Run the tests using:

```powershell
python -m pytest -v -s
```

**Testing status:** Automated tests are currently being developed and expanded. Some tests may depend on existing test database records. Test-data isolation and reproducibility are still being improved.

## Docker & Docker Compose

The application can also run in containers using Docker and Docker Compose.

The Docker setup includes:

- A Docker image for the FastAPI application.
- A separate PostgreSQL container.
- Docker Compose for managing the application and database services.
- Environment-based configuration.
- Persistent PostgreSQL storage using Docker volumes.
- Database migrations executed inside the API container using Alembic.

### Running with Docker Compose

Make sure Docker Desktop is installed and running.

Configure the required Docker environment variables in your `.env` file, including the Docker database URL and PostgreSQL credentials.

Build the application image and start the services:

```powershell
docker compose up --build -d
```

Apply database migrations:

```powershell
docker compose exec api alembic upgrade head
```

The interactive API documentation is available at:

http://localhost:8000/docs

To stop the containers:

```powershell
docker compose down
```

## Project Status

The core backend functionality has been implemented, and the application can run both locally and in a Docker Compose environment.

**Completed:**
- Core REST API development using FastAPI.
- PostgreSQL database integration with SQLAlchemy 2.0.
- Database schema management using Alembic.
- JWT authentication and role-based authorization.
- Automated testing with Pytest (ongoing expansion).
- Docker containerization of the FastAPI application.
- Docker Compose configuration for running FastAPI and PostgreSQL as separate services.
- Persistent PostgreSQL storage using Docker volumes.

**Next Steps:**
- Improve project structure and modularity.
- Improve test isolation and reproducibility.
- Deploy the application to a remote server.
- Configure production-ready deployment and HTTPS.