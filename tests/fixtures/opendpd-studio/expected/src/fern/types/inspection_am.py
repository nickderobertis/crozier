

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .am_trace import AmTrace
from .inspection_am_kind import InspectionAmKind


class InspectionAm(UniversalBaseModel):
    amp_in: typing.List[float]
    kind: InspectionAmKind
    n_points: int
    n_samples: int
    note: str
    stride: int
    traces: typing.List[AmTrace]
    version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
