

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamManualReviewToolName(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    NUFF = "NUFF"
    GOOGLE_ADMIN = "GOOGLE_ADMIN"
    YOUTUBE = "YOUTUBE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        nuff: typing.Callable[[], T_Result],
        google_admin: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamManualReviewToolName.UNKNOWN:
            return unknown()
        if self is AbuseiamManualReviewToolName.NUFF:
            return nuff()
        if self is AbuseiamManualReviewToolName.GOOGLE_ADMIN:
            return google_admin()
        if self is AbuseiamManualReviewToolName.YOUTUBE:
            return youtube()
