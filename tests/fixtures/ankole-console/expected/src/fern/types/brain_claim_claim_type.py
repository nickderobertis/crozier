

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BrainClaimClaimType(enum.StrEnum):
    FACT = "fact"
    TAKE = "take"

    def visit(self, fact: typing.Callable[[], T_Result], take: typing.Callable[[], T_Result]) -> T_Result:
        if self is BrainClaimClaimType.FACT:
            return fact()
        if self is BrainClaimClaimType.TAKE:
            return take()
