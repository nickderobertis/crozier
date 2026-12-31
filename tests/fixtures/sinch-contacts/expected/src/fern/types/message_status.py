

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .message_status_status import MessageStatusStatus


class MessageStatus(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique ID of the message.
    """

    status: MessageStatusStatus = pydantic.Field()
    """
    Initial status of the message.
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Time when the message was created."),
    ]
    """
    Time when the message was created.
    """

    delivered_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deliveredAt"),
        pydantic.Field(alias="deliveredAt", description="Time when the message was delivered."),
    ] = None
    """
    Time when the message was delivered.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
