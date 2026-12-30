

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssetStatsResponseDto(UniversalBaseModel):
    images: int = pydantic.Field()
    """
    Number of images
    """

    total: int = pydantic.Field()
    """
    Total number of assets
    """

    videos: int = pydantic.Field()
    """
    Number of videos
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
