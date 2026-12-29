

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundsPaymentsItemIdType(enum.StrEnum):
    STELLAR = "stellar"
    EXTERNAL = "external"

    def visit(self, stellar: typing.Callable[[], T_Result], external: typing.Callable[[], T_Result]) -> T_Result:
        if self is RefundsPaymentsItemIdType.STELLAR:
            return stellar()
        if self is RefundsPaymentsItemIdType.EXTERNAL:
            return external()
