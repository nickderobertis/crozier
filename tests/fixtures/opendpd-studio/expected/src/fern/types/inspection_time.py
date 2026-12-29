

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .inspection_time_kind import InspectionTimeKind
from .iq_trace import IqTrace


class InspectionTime(UniversalBaseModel):
    kind: InspectionTimeKind
    n: int
    n_samples: int
    start: int
    traces: typing.List[IqTrace]
    version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
