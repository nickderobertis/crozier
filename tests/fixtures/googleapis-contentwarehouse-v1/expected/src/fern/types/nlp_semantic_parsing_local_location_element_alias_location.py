

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalLocationElementAliasLocation(enum.StrEnum):
    """
    The following fields (alias_location, qref_location, and saft_location) should have at most one non-empty value between them.
    """

    UNDEFINED = "UNDEFINED"
    HERE = "HERE"
    HOME = "HOME"
    WORK = "WORK"
    NICKNAME = "NICKNAME"
    NEXT_DESTINATION = "NEXT_DESTINATION"

    def visit(
        self,
        undefined: typing.Callable[[], T_Result],
        here: typing.Callable[[], T_Result],
        home: typing.Callable[[], T_Result],
        work: typing.Callable[[], T_Result],
        nickname: typing.Callable[[], T_Result],
        next_destination: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalLocationElementAliasLocation.UNDEFINED:
            return undefined()
        if self is NlpSemanticParsingLocalLocationElementAliasLocation.HERE:
            return here()
        if self is NlpSemanticParsingLocalLocationElementAliasLocation.HOME:
            return home()
        if self is NlpSemanticParsingLocalLocationElementAliasLocation.WORK:
            return work()
        if self is NlpSemanticParsingLocalLocationElementAliasLocation.NICKNAME:
            return nickname()
        if self is NlpSemanticParsingLocalLocationElementAliasLocation.NEXT_DESTINATION:
            return next_destination()
