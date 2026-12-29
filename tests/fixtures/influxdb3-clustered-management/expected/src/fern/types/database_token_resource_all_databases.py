

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatabaseTokenResourceAllDatabases(enum.StrEnum):
    """
    A resource value for a database token permission that refers to all databases
    """

    ALL = "*"

    def visit(self, all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is DatabaseTokenResourceAllDatabases.ALL:
            return all_()
