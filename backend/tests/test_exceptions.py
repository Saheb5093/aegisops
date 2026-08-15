import asyncio
import json

from starlette.requests import Request

from app.core.exception_handlers import (
    aegisops_exception_handler,
    unexpected_exception_handler,
)
from app.core.exceptions import AegisOpsException


def create_request(request_id: str) -> Request:
    scope = {
        "type": "http",
        "method": "GET",
        "path": "/test",
        "headers": [],
    }

    request = Request(scope)
    request.state.request_id = request_id

    return request


def test_controlled_application_error() -> None:
    request = create_request("test-request-001")

    exception = AegisOpsException(
        code="TEST_APPLICATION_ERROR",
        message="This is a controlled application error.",
        status_code=400,
    )

    response = asyncio.run(
        aegisops_exception_handler(request, exception)
    )

    assert response.status_code == 400

    data = json.loads(response.body)

    assert data["error"]["code"] == "TEST_APPLICATION_ERROR"
    assert data["error"]["message"] == (
        "This is a controlled application error."
    )
    assert data["error"]["request_id"] == "test-request-001"


def test_unexpected_application_error() -> None:
    request = create_request("test-request-002")

    exception = RuntimeError("Simulated unexpected failure.")

    response = asyncio.run(
        unexpected_exception_handler(request, exception)
    )

    assert response.status_code == 500

    data = json.loads(response.body)

    assert data["error"]["code"] == "INTERNAL_SERVER_ERROR"
    assert data["error"]["message"] == (
        "An unexpected error occurred."
    )
    assert data["error"]["request_id"] == "test-request-002"