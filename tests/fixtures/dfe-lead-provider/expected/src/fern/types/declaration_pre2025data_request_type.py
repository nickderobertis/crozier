

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPre2025DataRequestType(enum.StrEnum):
    PARTICIPANT_DECLARATION = "participant-declaration"

    def visit(self, participant_declaration: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationPre2025DataRequestType.PARTICIPANT_DECLARATION:
            return participant_declaration()
