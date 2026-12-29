

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .complete_status import CompleteStatus


class MediaBase(CompleteStatus):
    media_id: str = pydantic.Field()
    """
    Identifier for the media
    """

    media_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    video.dev hosted media url
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
