

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .logs_info import LogsInfo


class Logs(UniversalBaseModel):
    asset: str = pydantic.Field()
    """
    The asset related to the entry.
    """

    booking_uid: str = pydantic.Field()
    """
    UID of the log entry.
    """

    collateral: typing.Optional[str] = pydantic.Field(default=None)
    """
    Currency of the associated entry.
    """

    contract: typing.Optional[str] = pydantic.Field(default=None)
    """
    The contract related to the entry, if applicable.
    """

    date: dt.datetime = pydantic.Field()
    """
    The RFC 3339 formatted date-time.
    """

    execution: str = pydantic.Field()
    """
    UID of the associated execution.
    """

    fee: float = pydantic.Field()
    """
    Fee paid.
    """

    funding_rate: float = pydantic.Field()
    """
    Absolute funding rate at the time of entry.
    """

    id: int = pydantic.Field()
    """
    Log entry ID.
    """

    info: LogsInfo = pydantic.Field()
    """
    Short description of the entry.
    """

    margin_account: str = pydantic.Field()
    """
    Name of the wallet associated with the entry.
    """

    mark_price: float = pydantic.Field()
    """
    Mark price at the time the trade was executed.
    """

    new_average_entry_price: float = pydantic.Field()
    """
    Average entry price of the position after this trade.
    """

    new_balance: float = pydantic.Field()
    """
    New balance of the wallet or position size after the action.
    """

    old_average_entry_price: float = pydantic.Field()
    """
    Average entry price of the position before this trade.
    """

    old_balance: float = pydantic.Field()
    """
    Account balance before the action described in `info`.
    """

    realized_funding: float = pydantic.Field()
    """
    Funding realized due to a position change or the end of a funding rate period.
    """

    realized_pnl: float = pydantic.Field()
    """
    Realized profit and loss by reducing the position.
    """

    trade_price: float = pydantic.Field()
    """
    Price at which the trade was executed.
    """

    conversion_spread_percentage: typing.Optional[float] = pydantic.Field(default=None)
    """
    Percentage conversion spread used in a currency conversion.
    """

    liquidation_fee: typing.Optional[float] = pydantic.Field(default=None)
    """
    Liquidation fee associated with a liquidation or assignment entry.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
