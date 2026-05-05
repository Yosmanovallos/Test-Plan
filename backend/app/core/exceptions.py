from typing import Any, Dict, Optional

class AppException(Exception):
    def __init__(self, message: str, status_code: int = 500, detail: Optional[Any] = None):
        self.message = message
        self.status_code = status_code
        self.detail = detail
        super().__init__(self.message)

class NotFoundException(AppException):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message=message, status_code=404)

class ValidationException(AppException):
    def __init__(self, message: str = "Validation failed", detail: Optional[Any] = None):
        super().__init__(message=message, status_code=422, detail=detail)

class AIProviderException(AppException):
    def __init__(self, message: str = "AI Provider error", detail: Optional[Any] = None):
        super().__init__(message=message, status_code=502, detail=detail)
