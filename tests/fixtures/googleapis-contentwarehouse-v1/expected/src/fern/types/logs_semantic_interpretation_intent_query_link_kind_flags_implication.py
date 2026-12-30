

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsSemanticInterpretationIntentQueryLinkKindFlagsImplication(enum.StrEnum):
    NO_IMPLICATION = "NO_IMPLICATION"
    IMPLIED_BY = "IMPLIED_BY"
    IMPLIES = "IMPLIES"
    BIDIRECTIONAL_IMPLICATION = "BIDIRECTIONAL_IMPLICATION"
    UNDERMERGED = "UNDERMERGED"

    def visit(
        self,
        no_implication: typing.Callable[[], T_Result],
        implied_by: typing.Callable[[], T_Result],
        implies: typing.Callable[[], T_Result],
        bidirectional_implication: typing.Callable[[], T_Result],
        undermerged: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsImplication.NO_IMPLICATION:
            return no_implication()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsImplication.IMPLIED_BY:
            return implied_by()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsImplication.IMPLIES:
            return implies()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsImplication.BIDIRECTIONAL_IMPLICATION:
            return bidirectional_implication()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsImplication.UNDERMERGED:
            return undermerged()
