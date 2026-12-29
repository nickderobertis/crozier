

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .discord_v1image import DiscordV1Image


class DiscordV1ListImagesResponse(UniversalBaseModel):
    images: typing.Optional[typing.List[DiscordV1Image]] = None
    is_last_page: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
