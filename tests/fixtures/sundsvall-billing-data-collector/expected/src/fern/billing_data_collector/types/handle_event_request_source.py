

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class HandleEventRequestSource(enum.StrEnum):
    CONTRACT = "CONTRACT"
    OPENE = "OPENE"

    def visit(self, contract: typing.Callable[[], T_Result], opene: typing.Callable[[], T_Result]) -> T_Result:
        if self is HandleEventRequestSource.CONTRACT:
            return contract()
        if self is HandleEventRequestSource.OPENE:
            return opene()
