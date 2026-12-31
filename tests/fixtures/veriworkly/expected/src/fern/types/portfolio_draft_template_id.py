

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortfolioDraftTemplateId(enum.StrEnum):
    SIGNAL = "signal"
    ATELIER = "atelier"
    NIMBUS = "nimbus"
    CIPHER = "cipher"

    def visit(
        self,
        signal: typing.Callable[[], T_Result],
        atelier: typing.Callable[[], T_Result],
        nimbus: typing.Callable[[], T_Result],
        cipher: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PortfolioDraftTemplateId.SIGNAL:
            return signal()
        if self is PortfolioDraftTemplateId.ATELIER:
            return atelier()
        if self is PortfolioDraftTemplateId.NIMBUS:
            return nimbus()
        if self is PortfolioDraftTemplateId.CIPHER:
            return cipher()
