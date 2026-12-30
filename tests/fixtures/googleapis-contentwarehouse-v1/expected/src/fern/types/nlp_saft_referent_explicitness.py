

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftReferentExplicitness(enum.StrEnum):
    NAMED = "NAMED"
    DEFINITE = "DEFINITE"
    INDEFINITE = "INDEFINITE"

    def visit(
        self,
        named: typing.Callable[[], T_Result],
        definite: typing.Callable[[], T_Result],
        indefinite: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftReferentExplicitness.NAMED:
            return named()
        if self is NlpSaftReferentExplicitness.DEFINITE:
            return definite()
        if self is NlpSaftReferentExplicitness.INDEFINITE:
            return indefinite()
