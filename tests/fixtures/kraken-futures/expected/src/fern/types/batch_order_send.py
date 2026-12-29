

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .batch_order_send_order_type import BatchOrderSendOrderType
from .batch_order_send_side import BatchOrderSendSide
from .batch_order_send_trailing_stop_deviation_unit import BatchOrderSendTrailingStopDeviationUnit
from .batch_order_send_trigger_signal import BatchOrderSendTriggerSignal


class BatchOrderSend(UniversalBaseModel):
    order_tag: str = pydantic.Field()
    """
    An arbitrary string provided client-side to tag the order for mapping order sending instructions to the API's response.
    """

    order_type: typing_extensions.Annotated[
        BatchOrderSendOrderType,
        FieldMetadata(alias="orderType"),
        pydantic.Field(alias="orderType", description="Type of the order."),
    ]
    """
    Type of the order.
    """

    symbol: str = pydantic.Field()
    """
    The symbol of the Futures.
    """

    side: BatchOrderSendSide = pydantic.Field()
    """
    The direction of the order.
    """

    size: float = pydantic.Field()
    """
    The size associated with the order.
    """

    limit_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="limitPrice"),
        pydantic.Field(
            alias="limitPrice",
            description="The limit price associated with the order. Leave undefined if placing a trailing_stop order.",
        ),
    ] = None
    """
    The limit price associated with the order. Leave undefined if placing a trailing_stop order.
    """

    stop_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="stopPrice"),
        pydantic.Field(
            alias="stopPrice", description="The stop price associated with a stop order. Required if orderType is stp."
        ),
    ] = None
    """
    The stop price associated with a stop order. Required if orderType is stp.
    """

    cli_ord_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cliOrdId"),
        pydantic.Field(alias="cliOrdId", description="The globally unique order identity specified by the user."),
    ] = None
    """
    The globally unique order identity specified by the user.
    """

    trigger_signal: typing_extensions.Annotated[
        typing.Optional[BatchOrderSendTriggerSignal],
        FieldMetadata(alias="triggerSignal"),
        pydantic.Field(alias="triggerSignal"),
    ] = None
    reduce_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="reduceOnly"),
        pydantic.Field(
            alias="reduceOnly", description="Set to true if the order should only reduce an existing position."
        ),
    ] = None
    """
    Set to true if the order should only reduce an existing position.
    """

    trailing_stop_max_deviation: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="trailingStopMaxDeviation"),
        pydantic.Field(
            alias="trailingStopMaxDeviation",
            description="Required if the order type is trailing_stop. The maximum distance the trailing stop's trigger price may trail behind the trigger signal.",
        ),
    ] = None
    """
    Required if the order type is trailing_stop. The maximum distance the trailing stop's trigger price may trail behind the trigger signal.
    """

    trailing_stop_deviation_unit: typing_extensions.Annotated[
        typing.Optional[BatchOrderSendTrailingStopDeviationUnit],
        FieldMetadata(alias="trailingStopDeviationUnit"),
        pydantic.Field(
            alias="trailingStopDeviationUnit",
            description="Defines how the trailing trigger price is calculated from the requested trigger signal.",
        ),
    ] = None
    """
    Defines how the trailing trigger price is calculated from the requested trigger signal.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
