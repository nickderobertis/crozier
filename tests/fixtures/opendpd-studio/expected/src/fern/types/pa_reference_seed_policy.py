

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaReferenceSeedPolicy(enum.StrEnum):
    MATCH_LEGACY = "match_legacy"
    FIXED_SURROGATE = "fixed_surrogate"

    def visit(
        self, match_legacy: typing.Callable[[], T_Result], fixed_surrogate: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PaReferenceSeedPolicy.MATCH_LEGACY:
            return match_legacy()
        if self is PaReferenceSeedPolicy.FIXED_SURROGATE:
            return fixed_surrogate()
