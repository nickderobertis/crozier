

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentModifiersTense(enum.StrEnum):
    UNKNOWN_TENSE = "UNKNOWN_TENSE"
    PRESENT = "PRESENT"
    FUTURE = "FUTURE"
    PAST = "PAST"

    def visit(
        self,
        unknown_tense: typing.Callable[[], T_Result],
        present: typing.Callable[[], T_Result],
        future: typing.Callable[[], T_Result],
        past: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentModifiersTense.UNKNOWN_TENSE:
            return unknown_tense()
        if self is KnowledgeAnswersIntentModifiersTense.PRESENT:
            return present()
        if self is KnowledgeAnswersIntentModifiersTense.FUTURE:
            return future()
        if self is KnowledgeAnswersIntentModifiersTense.PAST:
            return past()
