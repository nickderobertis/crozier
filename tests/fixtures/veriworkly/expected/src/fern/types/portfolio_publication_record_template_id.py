

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortfolioPublicationRecordTemplateId(enum.StrEnum):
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
        if self is PortfolioPublicationRecordTemplateId.SIGNAL:
            return signal()
        if self is PortfolioPublicationRecordTemplateId.ATELIER:
            return atelier()
        if self is PortfolioPublicationRecordTemplateId.NIMBUS:
            return nimbus()
        if self is PortfolioPublicationRecordTemplateId.CIPHER:
            return cipher()
