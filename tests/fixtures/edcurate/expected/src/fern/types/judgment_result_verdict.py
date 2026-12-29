

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JudgmentResultVerdict(enum.StrEnum):
    USE_IT = "use_it"
    ADAPT_IT = "adapt_it"
    SKIP_IT = "skip_it"

    def visit(
        self,
        use_it: typing.Callable[[], T_Result],
        adapt_it: typing.Callable[[], T_Result],
        skip_it: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JudgmentResultVerdict.USE_IT:
            return use_it()
        if self is JudgmentResultVerdict.ADAPT_IT:
            return adapt_it()
        if self is JudgmentResultVerdict.SKIP_IT:
            return skip_it()
