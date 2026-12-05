

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_moderation_request_input_two_item_image_url_image_url import (
    CreateModerationRequestInputTwoItemImageUrlImageUrl,
)


class CreateModerationRequestInputTwoItemImageUrl(UniversalBaseModel):
    """
    An object describing an image to classify.
    """

    image_url: CreateModerationRequestInputTwoItemImageUrlImageUrl = pydantic.Field()
    """
    Contains either an image URL or a data URL for a base64 encoded image.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
