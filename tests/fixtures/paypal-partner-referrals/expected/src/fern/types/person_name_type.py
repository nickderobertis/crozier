

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PersonNameType(enum.StrEnum):
    """
    The person's name type.
    """

    LEGAL = "LEGAL"

    def visit(self, legal: typing.Callable[[], T_Result]) -> T_Result:
        if self is PersonNameType.LEGAL:
            return legal()
