

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortfolioPreviewTemplateId(enum.StrEnum):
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
        if self is PortfolioPreviewTemplateId.SIGNAL:
            return signal()
        if self is PortfolioPreviewTemplateId.ATELIER:
            return atelier()
        if self is PortfolioPreviewTemplateId.NIMBUS:
            return nimbus()
        if self is PortfolioPreviewTemplateId.CIPHER:
            return cipher()
