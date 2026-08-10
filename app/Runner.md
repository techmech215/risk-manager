cd /d C:\Users\shami\Envs\.finenv\Scripts
activate

cd /d D:\MyProjects\MyInvestmentWorkflow\zerodha_fastapi_project\

# Start server
uvicorn app.main:app --reload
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