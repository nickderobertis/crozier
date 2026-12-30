

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingNumberNumberModifier(enum.StrEnum):
    """
    NumberModifier is used to capture when the expression is not an absolute number, but a number expression to represent an increase/decrease/comparison. E.g. [10 more percent], [5 less].
    """

    UNKNOWN = "UNKNOWN"
    ADD = "ADD"
    SUBTRACT = "SUBTRACT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        add: typing.Callable[[], T_Result],
        subtract: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingNumberNumberModifier.UNKNOWN:
            return unknown()
        if self is NlpSemanticParsingNumberNumberModifier.ADD:
            return add()
        if self is NlpSemanticParsingNumberNumberModifier.SUBTRACT:
            return subtract()
