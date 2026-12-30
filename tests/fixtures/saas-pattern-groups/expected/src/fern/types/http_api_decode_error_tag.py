

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HttpApiDecodeErrorTag(enum.StrEnum):
    HTTP_API_DECODE_ERROR = "HttpApiDecodeError"

    def visit(self, http_api_decode_error: typing.Callable[[], T_Result]) -> T_Result:
        if self is HttpApiDecodeErrorTag.HTTP_API_DECODE_ERROR:
            return http_api_decode_error()
