

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .axis_convention import AxisConvention
from .rig_config import RigConfig


class CaptureSessionManifest(UniversalBaseModel):
    axis_convention: AxisConvention
    rigs: typing.List[RigConfig]
    capture_interval_seconds: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
