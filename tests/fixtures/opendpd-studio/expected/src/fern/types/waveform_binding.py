

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .waveform_spec import WaveformSpec


class WaveformBinding(UniversalBaseModel):
    """
    A dataset's link to the waveform its input column was captured from.

    ``input_offset_samples`` is the position of the dataset's first raw input sample inside one period of the
    waveform (instruments play a waveform in a loop); ``correlation`` is the normalised cross-correlation peak
    that established it. The binding never replaces the captured data: it only says which symbols were sent.
    """

    bound_at: typing.Optional[str] = None
    correlation: float
    input_offset_samples: int
    input_sample_rate_hz: float
    package_sha256: typing.Optional[str] = None
    spec: WaveformSpec

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
