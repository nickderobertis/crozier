

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class XbSettlementFiatAsset(enum.StrEnum):
    USD = "USD"
    MXN = "MXN"
    COP = "COP"
    EUR = "EUR"
    GBP = "GBP"

    def visit(
        self,
        usd: typing.Callable[[], T_Result],
        mxn: typing.Callable[[], T_Result],
        cop: typing.Callable[[], T_Result],
        eur: typing.Callable[[], T_Result],
        gbp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is XbSettlementFiatAsset.USD:
            return usd()
        if self is XbSettlementFiatAsset.MXN:
            return mxn()
        if self is XbSettlementFiatAsset.COP:
            return cop()
        if self is XbSettlementFiatAsset.EUR:
            return eur()
        if self is XbSettlementFiatAsset.GBP:
            return gbp()
