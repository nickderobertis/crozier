

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class YoutubeMetadata(UniversalBaseModel):
    """
    Metadata from YouTube Data API results.
    """

    channel: str
    duration: typing.Optional[str] = None
    view_count: typing.Optional[int] = None
    published_date: typing.Optional[str] = None
    tags: typing.Optional[typing.List[str]] = None
    full_description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
