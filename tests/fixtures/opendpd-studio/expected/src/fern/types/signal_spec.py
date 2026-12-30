

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .signal_spec_amplitude_units import SignalSpecAmplitudeUnits
from .waveform_binding import WaveformBinding


class SignalSpec(UniversalBaseModel):
    """
    Signal metadata needed by evaluation profiles. Unknown values stay
    ``None``; they are never guessed. ``missing_for_legacy_evaluation`` names
    what the legacy profile still needs.
    """

    amplitude_units: typing.Optional[SignalSpecAmplitudeUnits] = None
    bandwidth_hz: typing.Optional[float] = None
    modulation: typing.Optional[str] = None
    n_sub_ch: typing.Optional[int] = None
    nperseg: typing.Optional[int] = None
    sample_rate_hz: typing.Optional[float] = None
    standard: typing.Optional[str] = None
    sub_channel_bandwidth_hz: typing.Optional[float] = None
    waveform: typing.Optional[WaveformBinding] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
