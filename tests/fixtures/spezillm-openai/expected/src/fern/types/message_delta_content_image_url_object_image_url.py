

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_delta_content_image_url_object_image_url_detail import MessageDeltaContentImageUrlObjectImageUrlDetail


class MessageDeltaContentImageUrlObjectImageUrl(UniversalBaseModel):
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL of the image, must be a supported image types: jpeg, jpg, png, gif, webp.
    """

    detail: typing.Optional[MessageDeltaContentImageUrlObjectImageUrlDetail] = pydantic.Field(default=None)
    """
    Specifies the detail level of the image. `low` uses fewer tokens, you can opt in to high resolution using `high`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
