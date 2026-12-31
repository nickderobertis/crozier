

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorCode(enum.StrEnum):
    """
    Error code.
    """

    NOT_FOUND = "notFound"
    BAD_REQUEST = "badRequest"
    FORBIDDEN = "forbidden"

    def visit(
        self,
        not_found: typing.Callable[[], T_Result],
        bad_request: typing.Callable[[], T_Result],
        forbidden: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorCode.NOT_FOUND:
            return not_found()
        if self is ErrorCode.BAD_REQUEST:
            return bad_request()
        if self is ErrorCode.FORBIDDEN:
            return forbidden()
