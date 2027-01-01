

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .message_attachment import MessageAttachment
from .message_direction import MessageDirection


class Message(UniversalBaseModel):
    """
    A message in the errand's conversation
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier
    """

    errand_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandId"),
        pydantic.Field(alias="errandId", description="The errand the message belongs to"),
    ] = None
    """
    The errand the message belongs to
    """

    direction: typing.Optional[MessageDirection] = pydantic.Field(default=None)
    """
    Direction
    """

    body: typing.Optional[str] = pydantic.Field(default=None)
    """
    Message text
    """

    author: typing.Optional[str] = pydantic.Field(default=None)
    """
    Author id
    """

    in_reply_to_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inReplyToId"),
        pydantic.Field(
            alias="inReplyToId", description="Id of the message this one replies to, when it is a reply (same errand)"
        ),
    ] = None
    """
    Id of the message this one replies to, when it is a reply (same errand)
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created timestamp
    """

    attachments: typing.Optional[typing.List[MessageAttachment]] = pydantic.Field(default=None)
    """
    Files attached to the message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
