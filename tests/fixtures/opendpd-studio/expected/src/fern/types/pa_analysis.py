

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PaAnalysis(UniversalBaseModel):
    am_input: typing.List[float]
    am_output: typing.List[float]
    am_pm_deg: typing.List[float]
    duration_ms: float
    frequency_mhz: typing.List[float]
    input_envelope: typing.List[float]
    input_papr_db: typing.Optional[float] = None
    input_psd: typing.List[float]
    input_rms: float
    n_samples: int
    notes: typing.List[str]
    output_envelope: typing.List[float]
    output_papr_db: typing.Optional[float] = None
    output_psd: typing.List[float]
    output_rms: float
    rms_gain_db: typing.Optional[float] = None
    states: typing.Dict[str, typing.List[float]]
    time_us: typing.List[float]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
