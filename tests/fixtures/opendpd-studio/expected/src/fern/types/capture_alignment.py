

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .alignment_diagnostic import AlignmentDiagnostic
from .capture_alignment_processing_version import CaptureAlignmentProcessingVersion
from .capture_alignment_role import CaptureAlignmentRole


class CaptureAlignment(UniversalBaseModel):
    """
    How one capture was aligned to the signal that was played, in capture units.
    """

    artifact_id: str
    boundary_method: typing.Optional[str] = None
    correlation: float
    declared_output_power_dbm: typing.Optional[float] = None
    delay_ns: typing.Optional[float] = None
    delay_samples: int
    diagnostics: typing.Optional[typing.List[AlignmentDiagnostic]] = None
    fractional_delay_samples: typing.Optional[float] = None
    gain_abs: float
    gain_db: float
    gain_phase_deg: float
    n_samples_raw: int
    peak_abs: float
    processing_version: typing.Optional[CaptureAlignmentProcessingVersion] = None
    raw_sha256: str
    resample_ratio: typing.Optional[typing.List[typing.Any]] = None
    rms: float
    role: CaptureAlignmentRole
    sample_rate_hz: float
    valid_sample_range: typing.Optional[typing.List[typing.Any]] = None
    wrapped: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
