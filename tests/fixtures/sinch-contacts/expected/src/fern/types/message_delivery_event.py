

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .message_delivery_event_status import MessageDeliveryEventStatus


class MessageDeliveryEvent(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique ID of the message.
    """

    status: MessageDeliveryEventStatus = pydantic.Field()
    """
    The delivery status of the message.
    """

    delivered_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deliveredAt"),
        pydantic.Field(alias="deliveredAt", description="Time of delivery, if delivered."),
    ] = None
    """
    Time of delivery, if delivered.
    """

    failure_reason: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="failureReason"),
        pydantic.Field(alias="failureReason", description="Reason for failure, if applicable."),
    ] = None
    """
    Reason for failure, if applicable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
