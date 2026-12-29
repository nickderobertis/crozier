

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .order_side import OrderSide
from .order_type import OrderType


class Order(UniversalBaseModel):
    order_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="orderId"),
        pydantic.Field(alias="orderId", description="The UID associated with the order."),
    ] = None
    """
    The UID associated with the order.
    """

    cli_ord_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cliOrdId"),
        pydantic.Field(alias="cliOrdId", description="The client order id, or null if the order does not have one."),
    ] = None
    """
    The client order id, or null if the order does not have one.
    """

    type: typing.Optional[OrderType] = pydantic.Field(default=None)
    """
    The type of the order.
    """

    symbol: typing.Optional[str] = pydantic.Field(default=None)
    """
    The symbol of the Futures.
    """

    side: typing.Optional[OrderSide] = pydantic.Field(default=None)
    """
    The side associated with the order.
    """

    quantity: typing.Optional[float] = pydantic.Field(default=None)
    """
    The quantity (size) associated with the order.
    """

    filled: typing.Optional[float] = pydantic.Field(default=None)
    """
    The total amount of the order that has been filled.
    """

    limit_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="limitPrice"),
        pydantic.Field(alias="limitPrice", description="The limit price associated with a limit order."),
    ] = None
    """
    The limit price associated with a limit order.
    """

    reduce_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="reduceOnly"),
        pydantic.Field(alias="reduceOnly", description="Whether the order is reduce-only or not."),
    ] = None
    """
    Whether the order is reduce-only or not.
    """

    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the order was placed.
    """

    last_update_timestamp: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastUpdateTimestamp"),
        pydantic.Field(alias="lastUpdateTimestamp", description="The date and time the order was last updated."),
    ] = None
    """
    The date and time the order was last updated.
    """

    reduced_quantity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="reducedQuantity"),
        pydantic.Field(
            alias="reducedQuantity",
            description="The amount of quantity that was removed before placement, or null if the order is not reduce-only.",
        ),
    ] = None
    """
    The amount of quantity that was removed before placement, or null if the order is not reduce-only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
