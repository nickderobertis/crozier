

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorResponseCode(enum.StrEnum):
    """
    Machine-readable error code
    """

    NOT_FOUND = "not_found"
    BAD_REQUEST = "bad_request"
    UNAUTHORIZED = "unauthorized"
    FORBIDDEN = "forbidden"
    METHOD_NOT_ALLOWED = "method_not_allowed"
    INTERNAL_ERROR = "internal_error"
    VALIDATION_FAILED = "validation_failed"
    RESOURCE_EXISTS = "resource_exists"
    RESOURCE_NOT_FOUND = "resource_not_found"
    SERVICE_UNAVAILABLE = "service_unavailable"

    def visit(
        self,
        not_found: typing.Callable[[], T_Result],
        bad_request: typing.Callable[[], T_Result],
        unauthorized: typing.Callable[[], T_Result],
        forbidden: typing.Callable[[], T_Result],
        method_not_allowed: typing.Callable[[], T_Result],
        internal_error: typing.Callable[[], T_Result],
        validation_failed: typing.Callable[[], T_Result],
        resource_exists: typing.Callable[[], T_Result],
        resource_not_found: typing.Callable[[], T_Result],
        service_unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorResponseCode.NOT_FOUND:
            return not_found()
        if self is ErrorResponseCode.BAD_REQUEST:
            return bad_request()
        if self is ErrorResponseCode.UNAUTHORIZED:
            return unauthorized()
        if self is ErrorResponseCode.FORBIDDEN:
            return forbidden()
        if self is ErrorResponseCode.METHOD_NOT_ALLOWED:
            return method_not_allowed()
        if self is ErrorResponseCode.INTERNAL_ERROR:
            return internal_error()
        if self is ErrorResponseCode.VALIDATION_FAILED:
            return validation_failed()
        if self is ErrorResponseCode.RESOURCE_EXISTS:
            return resource_exists()
        if self is ErrorResponseCode.RESOURCE_NOT_FOUND:
            return resource_not_found()
        if self is ErrorResponseCode.SERVICE_UNAVAILABLE:
            return service_unavailable()
