

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunStateDesiredState(enum.StrEnum):
    RUN = "run"
    PAUSED = "paused"
    CANCELLED = "cancelled"

    def visit(
        self,
        run: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunStateDesiredState.RUN:
            return run()
        if self is RunStateDesiredState.PAUSED:
            return paused()
        if self is RunStateDesiredState.CANCELLED:
            return cancelled()
