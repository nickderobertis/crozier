

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_delta_content_image_url_object_image_url import MessageDeltaContentImageUrlObjectImageUrl


class MessageDeltaContentImageUrlObject(UniversalBaseModel):
    """
    References an image URL in the content of a message.
    """

    index: int = pydantic.Field()
    """
    The index of the content part in the message.
    """

    image_url: typing.Optional[MessageDeltaContentImageUrlObjectImageUrl] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
