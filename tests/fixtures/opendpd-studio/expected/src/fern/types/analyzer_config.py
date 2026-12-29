

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analyzer_config_sample_format import AnalyzerConfigSampleFormat
from .analyzer_config_window import AnalyzerConfigWindow


class AnalyzerConfig(UniversalBaseModel):
    adjacent_offset_hz: typing.Optional[float] = None
    bandwidth_hz: typing.Optional[float] = None
    center_hz: typing.Optional[float] = None
    fft_size: typing.Optional[int] = None
    frequency_shift_hz: typing.Optional[float] = None
    i_column: typing.Optional[int] = None
    n_samples: typing.Optional[int] = None
    occupied_percent: typing.Optional[float] = None
    overlap: typing.Optional[str] = None
    q_column: typing.Optional[int] = None
    reference_gain_fit: typing.Optional[bool] = None
    remove_dc: typing.Optional[bool] = None
    sample_format: typing.Optional[AnalyzerConfigSampleFormat] = None
    sample_rate_hz: typing.Optional[float] = None
    samples_per_symbol: typing.Optional[int] = None
    start_sample: typing.Optional[int] = None
    symbol_offset: typing.Optional[int] = None
    window: typing.Optional[AnalyzerConfigWindow] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
