

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeRiskExternalAccountIdentificationCode(enum.StrEnum):
    """
    Name of the identification scheme, in a coded form as published in an external list.
    """

    EMIRATES_ID = "EmiratesID"
    TRADE_LICENCE_NUMBER = "TradeLicenceNumber"

    def visit(
        self, emirates_id: typing.Callable[[], T_Result], trade_licence_number: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AeRiskExternalAccountIdentificationCode.EMIRATES_ID:
            return emirates_id()
        if self is AeRiskExternalAccountIdentificationCode.TRADE_LICENCE_NUMBER:
            return trade_licence_number()
