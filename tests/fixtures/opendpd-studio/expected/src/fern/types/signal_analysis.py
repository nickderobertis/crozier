

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analyzer_config import AnalyzerConfig
from .analyzer_source_info import AnalyzerSourceInfo
from .signal_analysis_schema_version import SignalAnalysisSchemaVersion
from .signal_measurement import SignalMeasurement


class SignalAnalysis(UniversalBaseModel):
    ccdf_db: typing.List[float]
    ccdf_probability: typing.List[float]
    config: AnalyzerConfig
    envelope: typing.List[float]
    eye_i: typing.List[typing.List[float]]
    eye_q: typing.List[typing.List[float]]
    frequency_hz: typing.List[float]
    histogram_amplitude: typing.List[float]
    histogram_probability: typing.List[float]
    instantaneous_frequency_hz: typing.List[typing.Optional[float]]
    measurements: typing.List[SignalMeasurement]
    notes: typing.List[str]
    psd_dbfs_hz: typing.List[float]
    real_signal: bool
    reference_error_percent: typing.Optional[typing.List[float]] = None
    reference_sha256: typing.Optional[str] = None
    sample_count: int
    sample_range: typing.List[typing.Any]
    scatter_i: typing.List[float]
    scatter_q: typing.List[float]
    schema_version: typing.Optional[SignalAnalysisSchemaVersion] = None
    source: AnalyzerSourceInfo
    source_sha256: str
    spectrogram_dbfs_hz: typing.List[typing.List[float]]
    spectrogram_frequency_hz: typing.List[float]
    spectrogram_time_s: typing.List[float]
    time_i: typing.List[float]
    time_q: typing.List[float]
    time_s: typing.List[float]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
