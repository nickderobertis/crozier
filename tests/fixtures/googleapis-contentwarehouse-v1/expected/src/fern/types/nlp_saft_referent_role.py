

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftReferentRole(enum.StrEnum):
    CONTEXT = "CONTEXT"
    NARRATOR = "NARRATOR"
    ADDRESSEE = "ADDRESSEE"
    SUBJECT = "SUBJECT"

    def visit(
        self,
        context: typing.Callable[[], T_Result],
        narrator: typing.Callable[[], T_Result],
        addressee: typing.Callable[[], T_Result],
        subject: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftReferentRole.CONTEXT:
            return context()
        if self is NlpSaftReferentRole.NARRATOR:
            return narrator()
        if self is NlpSaftReferentRole.ADDRESSEE:
            return addressee()
        if self is NlpSaftReferentRole.SUBJECT:
            return subject()
