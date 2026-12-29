

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StopCriteria(enum.StrEnum):
    """
    An enumeration.
    """

    ALL_DONE = "all-done"
    MASTER_DONE = "master-done"

    def visit(self, all_done: typing.Callable[[], T_Result], master_done: typing.Callable[[], T_Result]) -> T_Result:
        if self is StopCriteria.ALL_DONE:
            return all_done()
        if self is StopCriteria.MASTER_DONE:
            return master_done()
