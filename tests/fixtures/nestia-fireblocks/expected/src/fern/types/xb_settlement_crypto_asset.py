

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class XbSettlementCryptoAsset(enum.StrEnum):
    """
    - XLM_USDC_5F3T : USDC over Stellar network
    """

    XLM_USDC5F3T = "XLM_USDC_5F3T"
    XLM = "XLM"

    def visit(self, xlm_usdc5f3t: typing.Callable[[], T_Result], xlm: typing.Callable[[], T_Result]) -> T_Result:
        if self is XbSettlementCryptoAsset.XLM_USDC5F3T:
            return xlm_usdc5f3t()
        if self is XbSettlementCryptoAsset.XLM:
            return xlm()
