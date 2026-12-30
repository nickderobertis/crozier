

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .alignment_diagnostic_stage import AlignmentDiagnosticStage


class AlignmentDiagnostic(UniversalBaseModel):
    """
    An ablation on the same retained samples; these are diagnostics, not profile metrics.
    """

    complex_fit_nmse_db: typing.Optional[float] = None
    correlation: float
    gain_abs: float
    gain_phase_deg: float
    magnitude_fit_nmse_db: typing.Optional[float] = None
    stage: AlignmentDiagnosticStage

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
