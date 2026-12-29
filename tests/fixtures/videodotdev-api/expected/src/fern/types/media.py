

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .media_base import MediaBase
from .media_media_info import MediaMediaInfo


class Media(MediaBase):
    media_info: typing.Optional[MediaMediaInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
