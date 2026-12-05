

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_content_image_url_object_image_url import MessageContentImageUrlObjectImageUrl


class MessageContentImageUrlObject(UniversalBaseModel):
    """
    References an image URL in the content of a message.
    """

    image_url: MessageContentImageUrlObjectImageUrl

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
