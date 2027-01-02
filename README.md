#  Python Systems Projects

![CI/CD](https://github.com/fernandoeliassalcedo2010-ctrl/python-systems/actions/workflows/ci.yml/badge.svg)

Backend projects focused on Systems Engineering, built with Python, FastAPI, PostgreSQL, Docker, and CI/CD.

##  Live API

The API is deployed on Railway and publicly accessible:

 **[https://mi-api-python-production-ad5fef97.up.railway.app/docs](https://mi-api-python-production-ad5fef97.up.railway.app/docs)**

##  Projects

### 1. Log Parser (`01-log-parser`)
 Reads a `.log` file and generates a JSON report with error counts.

### 2. OOP Servers (`02-oop-servers`)
 Uses Object-Oriented Programming to create, start, and stop servers, saving them to JSON.

### 3. Monitoring API (`03-api-monitor`)
 A REST API built with FastAPI that monitors system resources (CPU, RAM, Disk), stores data in PostgreSQL, and protects endpoints with JWT authentication.

**Features:**
- `GET /status` — Returns CPU, RAM, and Disk usage.
- `GET /historial` — Returns all stored records from PostgreSQL.
- `POST /registro_completo` — Registers a user with Pydantic validation.
- `POST /login` — Returns a JWT access token.
- `GET /perfil` — Protected endpoint (requires JWT token).

##  Tech Stack

- **Backend:** Python 3.12, FastAPI, Pydantic
- **Database:** PostgreSQL 15
- **Containerization:** Docker, Docker Compose
- **Authentication:** JWT (python-jose, passlib)
- **Testing:** Pytest, httpx
- **CI/CD:** GitHub Actions, Docker Hub
- **Deployment:** Railway

##  How to Run Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/fernandoeliassalcedo2010-ctrl/python-systems.git
   cd python-systems/03-api-monitor

2. Create a virtual environment:
   ```bash
   python -m venv env

  Activate it:
 ***Windows***:
    env\Scripts\activate
 ***Linux/Mac***:
    source env/bin/activate
 ##(either of the two options)

##  Screenshots

1. **GitHub Repository**
   ![Repo](docs/01-repo.png)

2. **CI/CD Pipeline**
   ![CI/CD](docs/02-ci-cd.png)

3. **PostgreSQL Integration**
   ![PostgreSQL](docs/03-postgres.png)

4. **Swagger UI (Live API)**
   ![Swagger](docs/04-swagger.png)

5. **Automated Tests (Pytest)**
   ![Pytest](docs/05-pytest.png)