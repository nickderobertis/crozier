

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scaling_info_amplitude_units import ScalingInfoAmplitudeUnits


class ScalingInfo(UniversalBaseModel):
    """
    What the amplitudes are relative to. Without a physical calibration no
    absolute power (dBm) or efficiency is derived from them.
    """

    amplitude_units: ScalingInfoAmplitudeUnits
    input_scaling: str
    physical_calibration: typing.Optional[bool] = None
    reference_gain: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
