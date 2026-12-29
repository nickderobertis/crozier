

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .maker_taker_order_direction import MakerTakerOrderDirection
from .maker_taker_order_order_type import MakerTakerOrderOrderType


class MakerTakerOrder(UniversalBaseModel):
    uid: str = pydantic.Field()
    """
    The unique identifier for the trade.
    """

    account_uid: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="accountUid"),
        pydantic.Field(
            alias="accountUid", description="The unique identifier for the account associated with the trade."
        ),
    ]
    """
    The unique identifier for the account associated with the trade.
    """

    tradeable: str = pydantic.Field()
    """
    The tradeable asset.
    """

    direction: MakerTakerOrderDirection = pydantic.Field()
    """
    The trade direction.
    """

    quantity: str = pydantic.Field()
    """
    The quantity of the tradeable asset.
    """

    filled: str = pydantic.Field()
    """
    The filled quantity of the trade.
    """

    timestamp: int = pydantic.Field()
    """
    The time of the trade in milliseconds since epoch.
    """

    limit_price: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="limitPrice"),
        pydantic.Field(alias="limitPrice", description="The limit price of the trade."),
    ]
    """
    The limit price of the trade.
    """

    order_type: typing_extensions.Annotated[
        MakerTakerOrderOrderType,
        FieldMetadata(alias="orderType"),
        pydantic.Field(alias="orderType", description="The type of order."),
    ]
    """
    The type of order.
    """

    client_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="clientId"),
        pydantic.Field(alias="clientId", description="The client ID associated with the order."),
    ]
    """
    The client ID associated with the order.
    """

    reduce_only: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="reduceOnly"),
        pydantic.Field(alias="reduceOnly", description="Whether the trade is a reduce-only order."),
    ]
    """
    Whether the trade is a reduce-only order.
    """

    last_update_timestamp: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="lastUpdateTimestamp"),
        pydantic.Field(
            alias="lastUpdateTimestamp", description="The last update timestamp for the order in milliseconds."
        ),
    ]
    """
    The last update timestamp for the order in milliseconds.
    """

    spot_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="spotData"),
        pydantic.Field(alias="spotData", description="Spot data associated with the trade, if applicable."),
    ] = None
    """
    Spot data associated with the trade, if applicable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
