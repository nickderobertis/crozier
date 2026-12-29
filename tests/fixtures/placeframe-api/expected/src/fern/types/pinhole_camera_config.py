

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pinhole_camera_config_orientation import PinholeCameraConfigOrientation


class PinholeCameraConfig(UniversalBaseModel):
    width: int
    height: int
    orientation: PinholeCameraConfigOrientation
    fx: float
    fy: float
    cx: float
    cy: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
