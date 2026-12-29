

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPost2024MentorDataRequestType(enum.StrEnum):
    PARTICIPANT_DECLARATION = "participant-declaration"

    def visit(self, participant_declaration: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationPost2024MentorDataRequestType.PARTICIPANT_DECLARATION:
            return participant_declaration()
