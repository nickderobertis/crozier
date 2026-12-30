

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .execute_event_type import ExecuteEventType
from .order import Order


class ExecuteEvent(UniversalBaseModel):
    type: typing.Optional[ExecuteEventType] = pydantic.Field(default=None)
    """
    The type of the API order event. Always "execution".
    """

    execution_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="executionId"),
        pydantic.Field(alias="executionId", description="The UID associated with the execution."),
    ] = None
    """
    The UID associated with the execution.
    """

    order_prior_edit: typing_extensions.Annotated[
        typing.Optional[Order], FieldMetadata(alias="orderPriorEdit"), pydantic.Field(alias="orderPriorEdit")
    ] = None
    order_prior_execution: typing_extensions.Annotated[
        typing.Optional[Order], FieldMetadata(alias="orderPriorExecution"), pydantic.Field(alias="orderPriorExecution")
    ] = None
    taker_reduced_quantity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="takerReducedQuantity"),
        pydantic.Field(
            alias="takerReducedQuantity",
            description="The amount of quantity that was removed from the order before execution, or null if the order is not reduce-only.",
        ),
    ] = None
    """
    The amount of quantity that was removed from the order before execution, or null if the order is not reduce-only.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    The price of the execution.
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    The executed amount.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
