

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .inspection_spectrum_axis import InspectionSpectrumAxis
from .inspection_spectrum_kind import InspectionSpectrumKind
from .spectrum_bands import SpectrumBands
from .spectrum_trace import SpectrumTrace


class InspectionSpectrum(UniversalBaseModel):
    axis: InspectionSpectrumAxis
    bands: typing.Optional[SpectrumBands] = None
    estimator: str
    frequency: typing.List[float]
    kind: InspectionSpectrumKind
    n_samples: int
    nperseg: int
    sample_rate_hz: typing.Optional[float] = None
    traces: typing.List[SpectrumTrace]
    version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
