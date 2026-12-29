

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .maker_taker_order import MakerTakerOrder
from .maker_taker_order_data import MakerTakerOrderData


class ExecutionData(UniversalBaseModel):
    uid: str = pydantic.Field()
    """
    The unique identifier for the trade execution.
    """

    maker_order: typing_extensions.Annotated[
        MakerTakerOrder, FieldMetadata(alias="makerOrder"), pydantic.Field(alias="makerOrder")
    ]
    taker_order: typing_extensions.Annotated[
        MakerTakerOrder, FieldMetadata(alias="takerOrder"), pydantic.Field(alias="takerOrder")
    ]
    timestamp: int = pydantic.Field()
    """
    The timestamp of the trade execution in milliseconds since epoch.
    """

    quantity: str = pydantic.Field()
    """
    The quantity of the trade.
    """

    price: str = pydantic.Field()
    """
    The price at which the trade was executed.
    """

    mark_price: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="markPrice"),
        pydantic.Field(alias="markPrice", description="The mark price at the time of the trade."),
    ]
    """
    The mark price at the time of the trade.
    """

    limit_filled: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="limitFilled"),
        pydantic.Field(alias="limitFilled", description="Whether the trade filled the limit order."),
    ]
    """
    Whether the trade filled the limit order.
    """

    old_taker_order: typing_extensions.Annotated[
        MakerTakerOrder, FieldMetadata(alias="oldTakerOrder"), pydantic.Field(alias="oldTakerOrder")
    ]
    usd_value: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="usdValue"),
        pydantic.Field(alias="usdValue", description="The USD value of the trade."),
    ]
    """
    The USD value of the trade.
    """

    maker_order_data: typing_extensions.Annotated[
        MakerTakerOrderData, FieldMetadata(alias="makerOrderData"), pydantic.Field(alias="makerOrderData")
    ]
    taker_order_data: typing_extensions.Annotated[
        MakerTakerOrderData, FieldMetadata(alias="takerOrderData"), pydantic.Field(alias="takerOrderData")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
