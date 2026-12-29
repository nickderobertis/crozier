

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentalTitleGenerateResponseStatus(enum.StrEnum):
    GENERATED = "generated"
    FALLBACK = "fallback"
    UNTITLED = "untitled"

    def visit(
        self,
        generated: typing.Callable[[], T_Result],
        fallback: typing.Callable[[], T_Result],
        untitled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExperimentalTitleGenerateResponseStatus.GENERATED:
            return generated()
        if self is ExperimentalTitleGenerateResponseStatus.FALLBACK:
            return fallback()
        if self is ExperimentalTitleGenerateResponseStatus.UNTITLED:
            return untitled()
