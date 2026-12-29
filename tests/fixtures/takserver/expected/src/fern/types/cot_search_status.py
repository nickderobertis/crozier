

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CotSearchStatus(enum.StrEnum):
    NEW = "NEW"
    SUBMITTED = "SUBMITTED"
    PROCESSING = "PROCESSING"
    SENDING = "SENDING"
    REPLAYING = "REPLAYING"
    DONE = "DONE"
    ERROR = "ERROR"

    def visit(
        self,
        new: typing.Callable[[], T_Result],
        submitted: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        sending: typing.Callable[[], T_Result],
        replaying: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CotSearchStatus.NEW:
            return new()
        if self is CotSearchStatus.SUBMITTED:
            return submitted()
        if self is CotSearchStatus.PROCESSING:
            return processing()
        if self is CotSearchStatus.SENDING:
            return sending()
        if self is CotSearchStatus.REPLAYING:
            return replaying()
        if self is CotSearchStatus.DONE:
            return done()
        if self is CotSearchStatus.ERROR:
            return error()
