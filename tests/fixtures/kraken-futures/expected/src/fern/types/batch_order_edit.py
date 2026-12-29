

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .batch_order_edit_trailing_stop_deviation_unit import BatchOrderEditTrailingStopDeviationUnit


class BatchOrderEdit(UniversalBaseModel):
    cli_ord_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cliOrdId"),
        pydantic.Field(alias="cliOrdId", description="Unique client order identifier."),
    ] = None
    """
    Unique client order identifier.
    """

    order_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Order ID.
    """

    size: typing.Optional[float] = pydantic.Field(default=None)
    """
    The size associated with the order.
    """

    limit_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="limitPrice"),
        pydantic.Field(alias="limitPrice", description="The limit price associated with the order."),
    ] = None
    """
    The limit price associated with the order.
    """

    stop_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="stopPrice"),
        pydantic.Field(
            alias="stopPrice",
            description="The stop price associated with a stop order. Required if old orderType is stp.",
        ),
    ] = None
    """
    The stop price associated with a stop order. Required if old orderType is stp.
    """

    trailing_stop_max_deviation: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="trailingStopMaxDeviation"),
        pydantic.Field(
            alias="trailingStopMaxDeviation",
            description="Maximum distance the trailing stop's trigger price may trail behind the trigger signal.",
        ),
    ] = None
    """
    Maximum distance the trailing stop's trigger price may trail behind the trigger signal.
    """

    trailing_stop_deviation_unit: typing_extensions.Annotated[
        typing.Optional[BatchOrderEditTrailingStopDeviationUnit],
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
