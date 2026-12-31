

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RequestBodyTooLargeErrorError(enum.StrEnum):
    REQUEST_BODY_TOO_LARGE = "request body too large"

    def visit(self, request_body_too_large: typing.Callable[[], T_Result]) -> T_Result:
        if self is RequestBodyTooLargeErrorError.REQUEST_BODY_TOO_LARGE:
            return request_body_too_large()
