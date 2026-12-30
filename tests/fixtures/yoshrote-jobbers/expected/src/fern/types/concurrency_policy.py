

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConcurrencyPolicy(enum.StrEnum):
    """
    Controls what happens when a cron fires and the previous run is still active.
    """

    ALWAYS = "always"
    SKIP_IF_RUNNING = "skip_if_running"

    def visit(self, always: typing.Callable[[], T_Result], skip_if_running: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConcurrencyPolicy.ALWAYS:
            return always()
        if self is ConcurrencyPolicy.SKIP_IF_RUNNING:
            return skip_if_running()
