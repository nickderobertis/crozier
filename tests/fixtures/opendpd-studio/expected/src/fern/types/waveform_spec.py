

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .waveform_spec_cyclic_prefix import WaveformSpecCyclicPrefix
from .waveform_spec_modulation import WaveformSpecModulation
from .waveform_spec_waveform_id import WaveformSpecWaveformId


class WaveformSpec(UniversalBaseModel):
    """
    Everything needed to regenerate a reference waveform bit for bit.
    """

    cyclic_prefix: typing.Optional[WaveformSpecCyclicPrefix] = None
    fft_size: typing.Optional[int] = None
    modulation: typing.Optional[WaveformSpecModulation] = None
    n_subframes: typing.Optional[int] = None
    occupied_subcarriers: typing.Optional[int] = None
    sample_rate_hz: typing.Optional[float] = None
    seed: typing.Optional[int] = None
    subcarrier_spacing_hz: typing.Optional[float] = None
    version: typing.Optional[int] = None
    waveform_id: typing.Optional[WaveformSpecWaveformId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
