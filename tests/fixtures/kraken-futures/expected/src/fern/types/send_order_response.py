

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .place_event import PlaceEvent
from .send_order_response_result import SendOrderResponseResult
from .send_order_response_send_status import SendOrderResponseSendStatus
from .send_order_response_status import SendOrderResponseStatus


class SendOrderResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="serverTime"),
        pydantic.Field(alias="serverTime", description="Server time in Coordinated Universal Time (UTC)."),
    ] = None
    """
    Server time in Coordinated Universal Time (UTC).
    """

    result: typing.Optional[SendOrderResponseResult] = pydantic.Field(default=None)
    """
    Indicates the success of the request.
    """

    order_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the order.
    """

    received_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="receivedTime"),
        pydantic.Field(alias="receivedTime", description="The date and time the order was received."),
    ] = None
    """
    The date and time the order was received.
    """

    order_events: typing_extensions.Annotated[
        typing.Optional[typing.List[PlaceEvent]],
        FieldMetadata(alias="orderEvents"),
        pydantic.Field(alias="orderEvents"),
    ] = None
    status: typing.Optional[SendOrderResponseStatus] = pydantic.Field(default=None)
    """
    The status of the order.
    """

    send_status: typing_extensions.Annotated[
        typing.Optional[SendOrderResponseSendStatus],
        FieldMetadata(alias="sendStatus"),
        pydantic.Field(alias="sendStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
