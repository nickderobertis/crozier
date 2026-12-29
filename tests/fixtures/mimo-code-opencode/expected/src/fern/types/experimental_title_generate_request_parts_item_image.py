

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experimental_title_generate_request_parts_item_image_mime import (
    ExperimentalTitleGenerateRequestPartsItemImageMime,
)


class ExperimentalTitleGenerateRequestPartsItemImage(UniversalBaseModel):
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
