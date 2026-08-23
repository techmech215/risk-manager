# Multi-Broker FastAPI System Generation Guide
Use the structured prompts below to rebuild or instantiate the updated multi-broker FastAPI system with Mobile+OTP authentication, Pydantic v2 settings, and centralized logging.

## Phase 1: Architecture, Configuration & Centralized Logging
Objective: Set up project scaffolding, Pydantic v2 settings, and file-rotated logging.

Requirements:

Config System: Use pydantic-settings (v2) with SettingsConfigDict (do NOT use inner class Config:). Include LOGGER_PATH defaulting to "logs/app.log".

Logging: Create app/core/logger.py initializing a custom logger with a RotatingFileHandler pointing to LOGGER_PATH and a standard StreamHandler.

Directory Scaffolding: Include app/api, app/core, app/services, app/models, app/schemas, app/interfaces.

Provide the directory layout tree and functional code for app/core/config.py and app/core/logger.py.

Phase 2: Database Schema & Models (No Password Column)
Objective: Build async SQLAlchemy models supporting multi-account broker mappings without legacy password fields.

Act as a Database Engineer. Generate SQLAlchemy async models and setup (app/core/database.py and app/models/models.py) with these exact rules:

users: Holds id, mobile (unique string, optional), is_active, created_at. Do NOT include password or hashed_password columns.

user_details: 1-to-1 relationship with users storing email (unique), dob, occupation.

accounts: Maps users to broker accounts. Stores broker_name, account_number, encrypted API keys, secrets, access tokens, and expiration times.

shares / holdings / mutual_funds: FK strictly to accounts.id.

Provide the complete models.py and database.py files.

Phase 3: Abstract Broker Interface (Strategy & Factory Pattern)
Objective: Implement broker abstraction so core business logic remains independent of specific broker APIs.

Act as a Principal Software Engineer. Implement the Strategy Design Pattern for broker integrations:

Abstract Base Class (BaseBroker): Define authenticate(), get_user_profile(), get_holdings(), get_positions().

Concrete Adapter (ZerodhaBroker): Implements BaseBroker using Zerodha KiteConnect wrapper methods.

Factory (BrokerFactory): Resolves and returns the configured active broker instance dynamically at runtime.

Provide full implementation code for app/interfaces/broker.py and app/services/broker_factory.py.

Phase 4: Mobile + OTP Authentication & JWT Security
Objective: Implement passwordless mobile authentication and JWT session protection. For now create one variable DEFAULT_OTP with value as 1234 for all users

Act as a Security Engineer. Build the auth router (app/api/routers/auth.py) meeting these conditions:

No /register Endpoint: Registration is handled internally during login. So every time user login he will provide mobile number in request login api will first check if mobile number exists in users table than proceed with login with the otp if not exists than call one function to first create the user record in users table with the given mobile number than proceed with login.

Login Logic:

Query User by mobile.

If User exists: Return constant token LOGIN_TOKEN = "1234" as access_token and refresh_token.

If User does NOT exist: Invoke helper register_user(mobile, db) to insert a new user row, then issue signed JWT access_token and refresh_token.

Token Routes: Include /refresh token exchange and /me current profile fetch using the get_current_user JWT validation dependency.

Provide the complete code for app/api/routers/auth.py.

Phase 5: Service Layer & Portfolio API Endpoints
Objective: Expose protected portfolio and profile routes connected to active broker sessions.

Act as a Lead Developer. Build services and API routers for platform functionality:

Portfolio Router (app/api/routers/portfolio.py):

GET /api/v1/portfolio/holdings: Fetches delivery equity holdings.

GET /api/v1/portfolio/positions: Fetches intraday and derivative positions.

User Profile Router (app/api/routers/user.py):

GET /api/v1/user/profile: Fetches active broker account details.

Broker OAuth Callbacks (/auth router):

GET /login-url, GET /callback, POST /generate-session.

All routes must require JWT authentication and log activity via app.core.logger. Provide full code for portfolio.py and user.py.

Phase 6: Testing & Verification Suite
Objective: Create automated integration tests reflecting Mobile + OTP auth and broker interactions.

Act as a QA Engineer. Set up pytest infrastructure (tests/conftest.py and tests/test_auth.py):

Fixtures: Async database session and AsyncClient configured for FastAPI.

Auth Test Cases:

Test /login with an existing mobile number (assert access_token == "1234").

Test /login with a new mobile number (assert auto-creation and valid JWT token structure).

Test /me endpoint with a valid Bearer token.

Log Check: Verify log entries are generated at LOGGER_PATH.