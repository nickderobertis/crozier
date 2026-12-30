

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PanoramaConfig(UniversalBaseModel):
    yaw: typing.Optional[float] = None
    pitch: typing.Optional[float] = None
    perspective_fov: typing.Optional[float] = None
    zoom: typing.Optional[float] = None
    aspect_ratio: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
