

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StartupOrder(enum.StrEnum):
    """
    An enumeration.
    """

    ANY = "any"
    MASTER_FIRST = "master-first"
    WORKERS_FIRST = "workers-first"

    def visit(
        self,
        any: typing.Callable[[], T_Result],
        master_first: typing.Callable[[], T_Result],
        workers_first: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StartupOrder.ANY:
            return any()
        if self is StartupOrder.MASTER_FIRST:
            return master_first()
        if self is StartupOrder.WORKERS_FIRST:
            return workers_first()
