Here is a structured sequence of prompts designed to build your scalable, multi-broker FastAPI system step by step.
------------------------------
## Phase 1: Project Architecture & Configuration
Objective: Establish a scalable, decoupled folder structure and dynamic configuration management.

Act as an expert Python Software Architect. Create a comprehensive prompt to set up a standard, highly scalable FastAPI project structure on Windows. 

The design must satisfy these core architectural requirements:
1. Avoid static values by using a robust config system (Pydantic-settings) reading from a `.env` file.2. Implement a decoupled, multi-layered architecture: API routes, Services, Repositories, and Core configurations.3. Architecture must natively support adding multiple brokers (e.g., Zerodha, AngelOne, Groww) in the future without modifying core business logic.

Output the complete directory layout tree (including standard directories like `app/api`, `app/core`, `app/services`, `app/repositories`, `app/models`, `app/schemas`, `config/`) and provide the complete, functional code for `app/core/config.py` using Pydantic Settings v2.

------------------------------
## Phase 2: Multi-Account Database Schema & SQLAlchemy Setup
Objective: Model a relational database supporting multi-user, multi-broker, and multi-account setups.

Act as a Senior Database Engineer. Create a prompt to set up a local PostgreSQL database connection on Windows using SQLAlchemy (async) and Alembic.

Generate the database schema and SQLAlchemy models based on these exact relationship rules:
1. `users` table: Holds core user auth data.
2. `accounts` table: Map a user to a specific broker account. A single user can have multiple accounts (e.g., Zerodha account A, Zerodha account B). Another user can also delegate their account to this user (Many-to-Many or multi-tenant mapping). Include columns for `broker_name`, `encrypted_api_key`, `encrypted_api_secret`, and `access_token`.
3. `shares` / `holdings` / `mutual_funds` tables: Must link directly to the specific `account_id`, NOT just the `user_id`, ensuring strict data isolation per broker account.

Provide the complete asynchronous database connection setup (`database.py`) and the SQLAlchemy model definitions for all 5 tables.

------------------------------
## Phase 3: Abstract Broker Interface (Strategy Pattern)
--shamim this is not done for design pattern
Objective: Prevent hardcoding Zerodha-specific logic to allow seamless additions of other brokers.

Act as a Principal Engineer specialized in Design Patterns. Create a prompt to implement the Strategy Design Pattern in Python to handle multiple brokers dynamically.

Requirements:
1. Define a strict ABC (Abstract Base Class) named `BaseBroker` in `app/interfaces/broker.py`. It must outline methods for: `authenticate()`, `get_profile()`, `get_holdings()`, `get_positions()`, and `place_order()`.
2. Implement a concrete class `ZerodhaBroker(BaseBroker)` that mimics interactions with the Zerodha Kite Connect API wrapper.
3. Implement a dynamic `BrokerFactory` class. This factory should accept an account's broker configuration from the database (e.g., "ZERODHA") and return the initialized, correct broker instance at runtime.

Provide the fully implemented, clean code for the abstract interface, the Zerodha implementation stub, and the runtime Factory class.

------------------------------
## Phase 4: Production-Grade Security & JWT Authentication
Objective: Secure the API layers using OAuth2, JWT tokens, and password hashing. [1] 

Act as a Cyber Security Engineer. Create a prompt to implement standard, robust security and JWT authentication in FastAPI.

Requirements:
1. Use `passlib[bcrypt]` for secure password hashing and verification.
2. Implement JWT token generation with variable expiration times, using `pyjwt` or `python-jose`.
3. Create a FastAPI dependency (`get_current_user`) that extracts the JWT from the Authorization header, validates it against the PostgreSQL database, and returns the current user model.4. Add an abstraction/helper layer to securely encrypt and decrypt broker API secrets before saving them to or reading them from the database.

Provide the entire code for `app/core/security.py` and the authentication routes in `app/api/v1/auth.py`.

------------------------------
## Phase 5: Service Layer & Dynamic API Endpoints
Objective: Build out business logic and expose secured endpoints to fetch data dynamically.

Act as a Lead FastAPI Developer. Create a prompt to build the service layer and REST API endpoints for user portfolio data.

Requirements:
1. Write the service layer logic that takes a `user_id` and a specific `account_id`, validates ownership/access, fetches credentials, initializes the correct broker via the `BrokerFactory`, and pulls live data.
2. Create endpoints under `/api/v1/portfolio/`: `/holdings`, `/profile`, and `/mutual-funds`.
3. All endpoints must accept an optional or mandatory `account_id` query parameter to route the request to the correct broker account dynamically.4. Protect all endpoints behind the JWT authentication dependency created earlier.

Provide the complete code for the service layer file and the corresponding FastAPI router file.

------------------------------
## Phase 6: Automated Testing Suite Configuration
Objective: Create a repeatable testing environment mimicking production setups without altering live data.

Act as a QA Automation Engineer. Create a prompt to build a comprehensive testing architecture for this multi-broker FastAPI system.

Requirements:
1. Design a structure for a dedicated `tests/` folder matching the standard application layout.
2. Create a `conftest.py` file utilizing `pytest` and `pytest-asyncio`. It must set up a clean, isolated in-memory or Docker-based test PostgreSQL database, run migrations, and provide a client fixture (`AsyncClient`).
3. Write mock test suites using `unittest.mock` to simulate Zerodha API responses, ensuring tests run reliably without making actual external HTTP requests to broker servers.4. Include a sample integration test for the login flow and a mocked portfolio fetch flow.

Provide the configuration layout and the complete code for `tests/conftest.py` and `tests/test_portfolio.py`.

------------------------------
## Next Steps to Proceed
To get started effectively, choose how you want to deploy these prompts:

* Would you like me to execute Phase 1 right now and write the complete repository layout and configuration files?
* Alternatively, let me know if you want to alter the database type (e.g., using a cloud instance vs local Windows Postgres) before generating the code.


[1] [https://pybit.es](https://pybit.es/articles/fastapi-learning-path/)
