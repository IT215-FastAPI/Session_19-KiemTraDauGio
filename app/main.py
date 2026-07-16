from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import IntegrityError

from app.database import init_db
from app.exceptions import AppException
from app.response_utils import build_response
from app.routers import clinic, doctor, health, license

app = FastAPI(title="Clinic Management API")

app.include_router(health.router)
app.include_router(clinic.router)
app.include_router(doctor.router)
app.include_router(license.router)

init_db()


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return build_response(
        status_code=exc.status_code,
        message=exc.message,
        path=str(request.url.path),
        error=exc.message,
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return build_response(
        status_code=422,
        message="Dữ liệu đầu vào không hợp lệ",
        path=str(request.url.path),
        error=str(exc.errors()),
    )


@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    return build_response(
        status_code=400,
        message="Vi phạm ràng buộc dữ liệu",
        path=str(request.url.path),
        error=str(exc.orig),
    )
