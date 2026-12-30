

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class LibraryAnalyzeClearCompletedRequestFilter(enum.StrEnum):
    ALL = "all"
    ERRORED = "errored"
    DONE = "done"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        errored: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LibraryAnalyzeClearCompletedRequestFilter.ALL:
            return all_()
        if self is LibraryAnalyzeClearCompletedRequestFilter.ERRORED:
            return errored()
        if self is LibraryAnalyzeClearCompletedRequestFilter.DONE:
            return done()
