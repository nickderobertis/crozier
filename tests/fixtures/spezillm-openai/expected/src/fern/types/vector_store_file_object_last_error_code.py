

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VectorStoreFileObjectLastErrorCode(enum.StrEnum):
    """
    One of `server_error` or `rate_limit_exceeded`.
    """

    SERVER_ERROR = "server_error"
    UNSUPPORTED_FILE = "unsupported_file"
    INVALID_FILE = "invalid_file"

    def visit(
        self,
        server_error: typing.Callable[[], T_Result],
        unsupported_file: typing.Callable[[], T_Result],
        invalid_file: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VectorStoreFileObjectLastErrorCode.SERVER_ERROR:
            return server_error()
        if self is VectorStoreFileObjectLastErrorCode.UNSUPPORTED_FILE:
            return unsupported_file()
        if self is VectorStoreFileObjectLastErrorCode.INVALID_FILE:
            return invalid_file()
