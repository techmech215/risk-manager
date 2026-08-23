cd /d C:\Users\shami\Envs\.finenv\Scripts
activate

cd /d D:\MyProjects\MyInvestmentWorkflow\zerodha_fastapi_project\

pip install -r requirements.txt

# Start server
uvicorn main:app --reload
========================================
http://127.0.0.1:8000/docs

/auth/login-url
https://kite.zerodha.com/connect/login?api_key=g62g1j07nh2fbv4h&v=3

========================================

{"status":"Authentication Successful","request_token":"3tqu6KOXI9iup3Of7FIr2Y0w9I1aP4US","action_taken":"login","login_type":"login","next_step":"Send a POST request to /auth/generate-session with this request_token to get your 24hr access token."}

======================================
/auth/generate-session
"access_token": "72xGSqYaPq7yDDUVrPFN4bRQ4hpbpDvs"

======================================
For the rest of the day, you can bypass logging in entirely. You can hit endpoints like /user/margins, /user/profile, or /orders/place directly, and they will load your trading profile instantly.

==================================
=============================


alembic init alembic

# Generate initial async migration
alembic revision --autogenerate -m "initial_schema"

# Apply migrations to local PostgreSQL database
alembic upgrade head

=============================
Test Runner Execution
pytest -v --asyncio-mode=auto

============================
Swagger Authorize
email - shamim@gmail.com
password - test

============================

Testing Database

https://console.aiven.io/signup/confirm
techmech215
Asdfjkl;@1029

postgres local
password - shamim


Server: localhostDatabase: postgresPort: 5432Username: postgres

----------------
Start Database
net start postgresql-x64-18

----
Create db
CREATE DATABASE fin_risk;

Connect to db
psql -U postgres
psql -U postgres -d fin_risk
\q


\c fin_risk

list all users of db
\du
\dt


create tables
psql -U postgres -d fin_risk -f "D:\MyProjects\MyInvestmentWorkflow\docs\database_design\create_tables.sql"

Get data
sqlcmd -S backend -d fin_risk -Q "SELECT * FROM users"
psql -U backend -d fin_risk -c "SELECT * FROM users"

Secure db
REVOKE CONNECT ON DATABASE fin_risk FROM PUBLIC;
CREATE USER backend WITH PASSWORD 'asdf_;lkj';

REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO backend;



============================

