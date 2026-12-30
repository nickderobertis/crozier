

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .max_order_response_result import MaxOrderResponseResult


class MaxOrderResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serverTime"),
        pydantic.Field(alias="serverTime", description="Server time in Coordinated Universal Time (UTC)"),
    ] = None
    """
    Server time in Coordinated Universal Time (UTC)
    """

    result: typing.Optional[MaxOrderResponseResult] = None
    max_buy_size: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxBuySize"),
        pydantic.Field(
            alias="maxBuySize",
            description="The maximum size of a buy order at the limit price or null if there is no market",
        ),
    ] = None
    """
    The maximum size of a buy order at the limit price or null if there is no market
    """

    max_sell_size: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxSellSize"),
        pydantic.Field(
            alias="maxSellSize",
            description="The maximum size of a sell order at the limit price or null if there is no market",
        ),
    ] = None
    """
    The maximum size of a sell order at the limit price or null if there is no market
    """

    buy_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="buyPrice"),
        pydantic.Field(
            alias="buyPrice",
            description="The limit price of the buy order or null if the order type was mkt and there is no market",
        ),
    ] = None
    """
    The limit price of the buy order or null if the order type was mkt and there is no market
    """

    sell_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sellPrice"),
        pydantic.Field(
            alias="sellPrice",
            description="The limit price of the sell order or null if the order type was mkt and there is no market",
        ),
    ] = None
    """
    The limit price of the sell order or null if the order type was mkt and there is no market
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
