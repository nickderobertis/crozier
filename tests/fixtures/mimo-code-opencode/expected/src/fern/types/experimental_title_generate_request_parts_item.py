

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experimental_title_generate_request_parts_item_image_mime import (
    ExperimentalTitleGenerateRequestPartsItemImageMime,
)


class ExperimentalTitleGenerateRequestPartsItem_Text(UniversalBaseModel):
    type: typing.Literal["text"] = "text"
    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ExperimentalTitleGenerateRequestPartsItem_Image(UniversalBaseModel):
    type: typing.Literal["image"] = "image"
    data: str
    mime: ExperimentalTitleGenerateRequestPartsItemImageMime
    filename: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ExperimentalTitleGenerateRequestPartsItem = typing_extensions.Annotated[
    typing.Union[ExperimentalTitleGenerateRequestPartsItem_Text, ExperimentalTitleGenerateRequestPartsItem_Image],
    pydantic.Field(discriminator="type"),
]
