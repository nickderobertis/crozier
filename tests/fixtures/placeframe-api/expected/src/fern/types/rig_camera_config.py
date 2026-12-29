

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .float3 import Float3
from .float4 import Float4
from .pinhole_camera_config import PinholeCameraConfig


class RigCameraConfig(UniversalBaseModel):
    id: str
    ref_sensor: bool
    rotation: Float4
    translation: Float3
    camera_config: PinholeCameraConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
