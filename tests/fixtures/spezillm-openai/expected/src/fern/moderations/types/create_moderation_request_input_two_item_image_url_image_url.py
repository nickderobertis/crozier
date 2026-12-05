

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreateModerationRequestInputTwoItemImageUrlImageUrl(UniversalBaseModel):
    """
    Contains either an image URL or a data URL for a base64 encoded image.
    """

    url: str = pydantic.Field()
    """
    Either a URL of the image or the base64 encoded image data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
