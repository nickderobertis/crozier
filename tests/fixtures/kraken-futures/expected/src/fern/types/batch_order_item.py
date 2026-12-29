

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .batch_order_edit_trailing_stop_deviation_unit import BatchOrderEditTrailingStopDeviationUnit
from .batch_order_send_order_type import BatchOrderSendOrderType
from .batch_order_send_side import BatchOrderSendSide
from .batch_order_send_trailing_stop_deviation_unit import BatchOrderSendTrailingStopDeviationUnit
from .batch_order_send_trigger_signal import BatchOrderSendTriggerSignal


class BatchOrderItem_Send(UniversalBaseModel):
    order: typing.Literal["send"] = "send"
    order_tag: str
    order_type: typing_extensions.Annotated[
        BatchOrderSendOrderType, FieldMetadata(alias="orderType"), pydantic.Field(alias="orderType")
    ]
    symbol: str
    side: BatchOrderSendSide
    size: float
    limit_price: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="limitPrice"), pydantic.Field(alias="limitPrice")
    ] = None
    stop_price: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="stopPrice"), pydantic.Field(alias="stopPrice")
    ] = None
    cli_ord_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cliOrdId"), pydantic.Field(alias="cliOrdId")
    ] = None
    trigger_signal: typing_extensions.Annotated[
        typing.Optional[BatchOrderSendTriggerSignal],
        FieldMetadata(alias="triggerSignal"),
        pydantic.Field(alias="triggerSignal"),
    ] = None
    reduce_only: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="reduceOnly"), pydantic.Field(alias="reduceOnly")
    ] = None
    trailing_stop_max_deviation: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="trailingStopMaxDeviation"),
        pydantic.Field(alias="trailingStopMaxDeviation"),
    ] = None
    trailing_stop_deviation_unit: typing_extensions.Annotated[
        typing.Optional[BatchOrderSendTrailingStopDeviationUnit],
        FieldMetadata(alias="trailingStopDeviationUnit"),
        pydantic.Field(alias="trailingStopDeviationUnit"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BatchOrderItem_Edit(UniversalBaseModel):
    order: typing.Literal["edit"] = "edit"
    cli_ord_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cliOrdId"), pydantic.Field(alias="cliOrdId")
    ] = None
    order_id: typing.Optional[str] = None
    size: typing.Optional[float] = None
    limit_price: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="limitPrice"), pydantic.Field(alias="limitPrice")
    ] = None
    stop_price: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="stopPrice"), pydantic.Field(alias="stopPrice")
    ] = None
    trailing_stop_max_deviation: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="trailingStopMaxDeviation"),
        pydantic.Field(alias="trailingStopMaxDeviation"),
    ] = None
    trailing_stop_deviation_unit: typing_extensions.Annotated[
        typing.Optional[BatchOrderEditTrailingStopDeviationUnit],
        FieldMetadata(alias="trailingStopDeviationUnit"),
        pydantic.Field(alias="trailingStopDeviationUnit"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BatchOrderItem_Cancel(UniversalBaseModel):
    order: typing.Literal["cancel"] = "cancel"
    cli_ord_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cliOrdId"), pydantic.Field(alias="cliOrdId")
    ] = None
    order_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


BatchOrderItem = typing_extensions.Annotated[
    typing.Union[BatchOrderItem_Send, BatchOrderItem_Edit, BatchOrderItem_Cancel], pydantic.Field(discriminator="order")
]
