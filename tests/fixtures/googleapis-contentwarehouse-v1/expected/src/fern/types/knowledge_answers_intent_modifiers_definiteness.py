

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentModifiersDefiniteness(enum.StrEnum):
    UNKNOWN_DEFINITENESS = "UNKNOWN_DEFINITENESS"
    DEFINITE = "DEFINITE"
    INDEFINITE = "INDEFINITE"

    def visit(
        self,
        unknown_definiteness: typing.Callable[[], T_Result],
        definite: typing.Callable[[], T_Result],
        indefinite: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentModifiersDefiniteness.UNKNOWN_DEFINITENESS:
            return unknown_definiteness()
        if self is KnowledgeAnswersIntentModifiersDefiniteness.DEFINITE:
            return definite()
        if self is KnowledgeAnswersIntentModifiersDefiniteness.INDEFINITE:
            return indefinite()
