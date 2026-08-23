from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse

class ServiceException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)

class IntegrationException(ServiceException):
    pass

async def service_exception_handler(request: Request, exc: ServiceException) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "Error", "message": exc.message}
    )
