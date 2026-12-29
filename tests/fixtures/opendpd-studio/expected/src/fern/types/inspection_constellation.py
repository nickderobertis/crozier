

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .constellation_trace import ConstellationTrace
from .inspection_constellation_status import InspectionConstellationStatus


class InspectionConstellation(UniversalBaseModel):
    active_subcarriers_per_carrier: typing.Optional[int] = None
    dataset_name: typing.Optional[str] = None
    demodulator: typing.Optional[str] = None
    fft_size: typing.Optional[int] = None
    modulation: typing.Optional[str] = None
    n_carriers: typing.Optional[int] = None
    note: str
    reason: typing.Optional[str] = None
    sample_range: typing.Optional[typing.List[typing.Any]] = None
    source_sample_range: typing.Optional[typing.List[typing.Any]] = None
    status: InspectionConstellationStatus
    traces: typing.Optional[typing.List[ConstellationTrace]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
