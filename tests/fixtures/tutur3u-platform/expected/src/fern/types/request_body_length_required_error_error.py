

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RequestBodyLengthRequiredErrorError(enum.StrEnum):
    REQUEST_BODY_CONTENT_LENGTH_REQUIRED = "request body content length required"

    def visit(self, request_body_content_length_required: typing.Callable[[], T_Result]) -> T_Result:
        if self is RequestBodyLengthRequiredErrorError.REQUEST_BODY_CONTENT_LENGTH_REQUIRED:
            return request_body_content_length_required()
