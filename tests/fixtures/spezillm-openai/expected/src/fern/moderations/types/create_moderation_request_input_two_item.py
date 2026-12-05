

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_moderation_request_input_two_item_image_url_image_url import (
    CreateModerationRequestInputTwoItemImageUrlImageUrl,
)


class CreateModerationRequestInputTwoItem_ImageUrl(UniversalBaseModel):
    type: typing.Literal["image_url"] = "image_url"
    image_url: CreateModerationRequestInputTwoItemImageUrlImageUrl

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateModerationRequestInputTwoItem_Text(UniversalBaseModel):
    type: typing.Literal["text"] = "text"
    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


CreateModerationRequestInputTwoItem = typing_extensions.Annotated[
    typing.Union[CreateModerationRequestInputTwoItem_ImageUrl, CreateModerationRequestInputTwoItem_Text],
    pydantic.Field(discriminator="type"),
]
