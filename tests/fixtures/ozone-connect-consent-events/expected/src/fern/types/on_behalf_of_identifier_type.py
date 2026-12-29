

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OnBehalfOfIdentifierType(enum.StrEnum):
    """
    Identifier Type
    """

    OTHER = "Other"

    def visit(self, other: typing.Callable[[], T_Result]) -> T_Result:
        if self is OnBehalfOfIdentifierType.OTHER:
            return other()
