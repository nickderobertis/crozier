

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LibraryStatsResponseDto(UniversalBaseModel):
    photos: int = pydantic.Field()
    """
    Number of photos
    """

    total: int = pydantic.Field()
    """
    Total number of assets
    """

    usage: int = pydantic.Field()
    """
    Storage usage in bytes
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
