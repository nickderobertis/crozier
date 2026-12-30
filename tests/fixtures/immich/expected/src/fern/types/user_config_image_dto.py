

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_config_generated_fullsize_image_dto import UserConfigGeneratedFullsizeImageDto
from .user_config_generated_image_dto import UserConfigGeneratedImageDto


class UserConfigImageDto(UniversalBaseModel):
    fullsize: UserConfigGeneratedFullsizeImageDto
    preview: UserConfigGeneratedImageDto
    thumbnail: UserConfigGeneratedImageDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
