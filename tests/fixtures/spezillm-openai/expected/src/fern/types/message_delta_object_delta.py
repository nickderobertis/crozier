

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_delta_object_delta_content_item import MessageDeltaObjectDeltaContentItem
from .message_delta_object_delta_role import MessageDeltaObjectDeltaRole


class MessageDeltaObjectDelta(UniversalBaseModel):
    """
    The delta containing the fields that have changed on the Message.
    """

    role: typing.Optional[MessageDeltaObjectDeltaRole] = pydantic.Field(default=None)
    """
    The entity that produced the message. One of `user` or `assistant`.
    """

    content: typing.Optional[typing.List[MessageDeltaObjectDeltaContentItem]] = pydantic.Field(default=None)
    """
    The content of the message in array of text and/or images.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
