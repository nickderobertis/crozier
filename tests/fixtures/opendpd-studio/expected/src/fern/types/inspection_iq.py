

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .inspection_iq_kind import InspectionIqKind
from .inspection_iq_mode import InspectionIqMode
from .iq_trace import IqTrace


class InspectionIq(UniversalBaseModel):
    kind: InspectionIqKind
    mode: InspectionIqMode
    n_samples: int
    stride: int
    traces: typing.List[IqTrace]
    version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
