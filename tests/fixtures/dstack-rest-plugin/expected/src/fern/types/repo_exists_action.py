

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepoExistsAction(enum.StrEnum):
    """
    An enumeration.
    """

    ERROR = "error"
    SKIP = "skip"

    def visit(self, error: typing.Callable[[], T_Result], skip: typing.Callable[[], T_Result]) -> T_Result:
        if self is RepoExistsAction.ERROR:
            return error()
        if self is RepoExistsAction.SKIP:
            return skip()
