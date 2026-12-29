

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .calibration_range import CalibrationRange
from .device_limits_colorization_mode_item import DeviceLimitsColorizationModeItem
from .device_limits_geometry import DeviceLimitsGeometry


class DeviceLimits(UniversalBaseModel):
    palette: typing.Optional[typing.Dict[str, typing.Any]] = None
    geometry: typing.Optional[DeviceLimitsGeometry] = None
    range: typing.Optional[typing.Dict[str, CalibrationRange]] = None
    colorization_mode: typing_extensions.Annotated[
        typing.Optional[typing.List[DeviceLimitsColorizationModeItem]],
        FieldMetadata(alias="colorizationMode"),
        pydantic.Field(alias="colorizationMode"),
    ] = None
    mode: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
