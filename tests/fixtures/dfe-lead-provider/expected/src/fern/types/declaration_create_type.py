

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationCreateType(enum.StrEnum):
    """
    The data type.
    """

    PARTICIPANT_DECLARATION = "participant-declaration"

    def visit(self, participant_declaration: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationCreateType.PARTICIPANT_DECLARATION:
            return participant_declaration()
