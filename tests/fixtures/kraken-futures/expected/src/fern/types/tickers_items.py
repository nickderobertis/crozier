

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TickersItems(UniversalBaseModel):
    tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tag for the type of instrument.
    """

    pair: typing.Optional[str] = pydantic.Field(default=None)
    """
    The currency pair.
    """

    symbol: typing.Optional[str] = pydantic.Field(default=None)
    """
    The symbol for the instrument.
    """

    mark_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="markPrice"),
        pydantic.Field(alias="markPrice", description="The mark price of the instrument."),
    ] = None
    """
    The mark price of the instrument.
    """

    bid: typing.Optional[float] = pydantic.Field(default=None)
    """
    The current bid price.
    """

    bid_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="bidSize"),
        pydantic.Field(alias="bidSize", description="The size of the current bid."),
    ] = None
    """
    The size of the current bid.
    """

    ask: typing.Optional[float] = pydantic.Field(default=None)
    """
    The current ask price.
    """

    ask_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="askSize"),
        pydantic.Field(alias="askSize", description="The size of the current ask."),
    ] = None
    """
    The size of the current ask.
    """

    vol24h: typing.Optional[int] = pydantic.Field(default=None)
    """
    The volume traded in the last 24 hours.
    """

    open_interest: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="openInterest"),
        pydantic.Field(alias="openInterest", description="The open interest in the market."),
    ] = None
    """
    The open interest in the market.
    """

    open24h: typing.Optional[float] = pydantic.Field(default=None)
    """
    The opening price in the last 24 hours.
    """

    index_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="indexPrice"),
        pydantic.Field(alias="indexPrice", description="The index price of the instrument."),
    ] = None
    """
    The index price of the instrument.
    """

    last: typing.Optional[float] = pydantic.Field(default=None)
    """
    The last traded price.
    """

    last_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastTime"),
        pydantic.Field(alias="lastTime", description="The timestamp of the last trade."),
    ] = None
    """
    The timestamp of the last trade.
    """

    last_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastSize"),
        pydantic.Field(alias="lastSize", description="The size of the last trade."),
    ] = None
    """
    The size of the last trade.
    """

    suspended: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the market is currently suspended.
    """

    funding_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fundingRate"),
        pydantic.Field(alias="fundingRate", description="The current funding rate."),
    ] = None
    """
    The current funding rate.
    """

    funding_rate_prediction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fundingRatePrediction"),
        pydantic.Field(alias="fundingRatePrediction", description="The predicted funding rate."),
    ] = None
    """
    The predicted funding rate.
    """

    post_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="postOnly"),
        pydantic.Field(alias="postOnly", description="Whether the order is post-only."),
    ] = None
    """
    Whether the order is post-only.
    """

    change24h: typing.Optional[float] = pydantic.Field(default=None)
    """
    The percentage change in price over the last 24 hours.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
