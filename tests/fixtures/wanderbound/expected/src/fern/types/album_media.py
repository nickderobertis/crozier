

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .panorama_config import PanoramaConfig


class AlbumMedia(UniversalBaseModel):
    uid: int
    aid: str
    name: str
    kind: str
    width: int
    height: int
    byte_size: int
    panorama: typing.Optional[PanoramaConfig] = None
    upgrade_candidate: typing.Optional[bool] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    panorama_candidate: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
