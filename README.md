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
- HTTPX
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
- Docker database URL (`DOCKER_DB_URL`).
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

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

**Note:** The AI integration endpoint is configured to communicate with the AI service through the Docker Compose service hostname (`ai`). If running the main API locally outside Docker, the AI service URL must be adjusted to match the local execution environment.

### 7. Running tests

Tests are written using Pytest and use a separate PostgreSQL test database.

Run the tests using:

```powershell
python -m pytest -v -s
```

**Testing status:** Automated tests are currently being developed and expanded. Some tests may depend on existing test database records. Test-data isolation and reproducibility are still being improved.

## AI Service Integration (Mock AI Service)

The project includes a separate mock AI service developed using FastAPI to practise service-to-service communication and AI integration architecture without depending on a paid external AI provider.

### Architecture

The Docker Compose environment runs three independent services:

- **API service:** The main English Learning Platform backend.
- **AI service:** A separate FastAPI application that simulates an AI service by returning a predefined response.
- **PostgreSQL service:** The database used by the main application.

### Service-to-Service Communication

The main FastAPI application uses HTTPX `AsyncClient` to send asynchronous HTTP POST requests to the separate AI service.

The AI service receives the student's question and returns a predefined answer. The main application processes the response and returns it to the client.

The two FastAPI applications communicate through the internal Docker Compose network using the AI service hostname (`ai`) and port `8001`.

### Error Handling

The main API includes exception handling for different communication and response-processing failures, including:

- Connection errors.
- Request timeouts.
- Other HTTPX request-related errors.
- Unsuccessful HTTP responses.
- Invalid JSON responses.

FastAPI response models are also used to validate the data returned by the main endpoint.

**Note:** This implementation uses a mock AI service with a fixed response. It demonstrates the integration architecture and communication workflow but does not yet connect to a real AI model or external AI provider.

## Docker & Docker Compose

The application runs in containers using Docker and Docker Compose.

The Docker setup includes:

- A Docker image for the main FastAPI application.
- A separate Docker image for the mock AI service.
- A separate PostgreSQL container.
- Docker Compose for managing all three services.
- Service-to-service communication through the internal Docker network.
- Environment-based configuration.
- Persistent PostgreSQL storage using Docker volumes.
- Database migrations executed inside the API container using Alembic.

### Running with Docker Compose

Make sure Docker Desktop is installed and running.

Configure the required Docker environment variables in your `.env` file, including the Docker database URL and PostgreSQL credentials.

Build the application images and start all services:

```powershell
docker compose up --build -d
```

This starts the main API, mock AI service, and PostgreSQL database.

Apply database migrations:

```powershell
docker compose exec api alembic upgrade head
```

The interactive API documentation is available at:

- Main API: [http://localhost:8000/docs](http://localhost:8000/docs)
- Mock AI service: [http://localhost:8001/docs](http://localhost:8001/docs)

To stop the containers:

```powershell
docker compose down
```

## Project Status

The core backend functionality has been implemented, and the application can run both locally and in a multi-container Docker Compose environment.

**Completed:**

- Core REST API development using FastAPI.
- PostgreSQL database integration with SQLAlchemy 2.0.
- Database schema management using Alembic.
- JWT authentication and role-based authorization.
- Automated testing with Pytest (ongoing expansion).
- Docker containerization of the main FastAPI application.
- Docker Compose configuration for running the main API and PostgreSQL as separate services.
- Persistent PostgreSQL storage using Docker volumes.
- Development of a separate mock AI service using FastAPI.
- Service-to-service communication using HTTPX asynchronous requests.
- Docker Compose configuration for running three independent services simultaneously.
- Exception handling for HTTP communication and response-processing errors.

**Next Steps:**

- Improve project structure and modularity.
- Improve test isolation and reproducibility.
- Deploy the application to a remote server.
- Configure production-ready deployment and HTTPS.
- Explore integration with an external AI provider.