

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaQuantificationLexical(enum.StrEnum):
    NONE = "NONE"
    ALL = "ALL"

    def visit(self, none: typing.Callable[[], T_Result], all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is NlpSemanticParsingModelsMediaQuantificationLexical.NONE:
            return none()
        if self is NlpSemanticParsingModelsMediaQuantificationLexical.ALL:
            return all_()
