

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .batch_status_object_order_events_item import BatchStatusObjectOrderEventsItem
from .batch_status_object_status import BatchStatusObjectStatus


class BatchStatusObject(UniversalBaseModel):
    cli_ord_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cliOrdId"),
        pydantic.Field(
            alias="cliOrdId",
            description="The unique client order identifier. This field is returned only if the order has a client order ID.",
        ),
    ] = None
    """
    The unique client order identifier. This field is returned only if the order has a client order ID.
    """

    date_time_received: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateTimeReceived"),
        pydantic.Field(alias="dateTimeReceived", description="The date and time the order was received."),
    ] = None
    """
    The date and time the order was received.
    """

    order_events: typing_extensions.Annotated[
        typing.Optional[typing.List[BatchStatusObjectOrderEventsItem]],
        FieldMetadata(alias="orderEvents"),
        pydantic.Field(alias="orderEvents"),
    ] = None
    order_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the order.
    """

    order_tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    The arbitrary string provided client-side when the order was sent for mapping order sending instructions to the API's response.
    """

    status: typing.Optional[BatchStatusObjectStatus] = pydantic.Field(default=None)
    """
    The status of the order.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
