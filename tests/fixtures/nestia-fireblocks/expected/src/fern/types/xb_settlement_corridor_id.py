

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class XbSettlementCorridorId(enum.StrEnum):
    """
    - MX_US : Mexico (MXN) to USA (USD)
    - CO_US : Colombia (COP) to USA (USD)
    - US_MX : USA (USD) to Mexico (MXN)
    - US_EU : USA (USD) to Europe Union (EUR)
    - US_UK : USA (USD) to United Kingdon (GBP)
    """

    MX_US = "MX_US"
    CO_US = "CO_US"
    US_MX = "US_MX"
    US_EU = "US_EU"
    US_UK = "US_UK"

    def visit(
        self,
        mx_us: typing.Callable[[], T_Result],
        co_us: typing.Callable[[], T_Result],
        us_mx: typing.Callable[[], T_Result],
        us_eu: typing.Callable[[], T_Result],
        us_uk: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is XbSettlementCorridorId.MX_US:
            return mx_us()
        if self is XbSettlementCorridorId.CO_US:
            return co_us()
        if self is XbSettlementCorridorId.US_MX:
            return us_mx()
        if self is XbSettlementCorridorId.US_EU:
            return us_eu()
        if self is XbSettlementCorridorId.US_UK:
            return us_uk()
