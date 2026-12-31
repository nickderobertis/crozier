

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortfolioPublicationTemplateId(enum.StrEnum):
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
        if self is PortfolioPublicationTemplateId.SIGNAL:
            return signal()
        if self is PortfolioPublicationTemplateId.ATELIER:
            return atelier()
        if self is PortfolioPublicationTemplateId.NIMBUS:
            return nimbus()
        if self is PortfolioPublicationTemplateId.CIPHER:
            return cipher()
