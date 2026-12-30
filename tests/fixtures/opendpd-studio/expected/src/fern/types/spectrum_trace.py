

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spectrum_trace_signal_node import SpectrumTraceSignalNode


class SpectrumTrace(UniversalBaseModel):
    name: str
    psd_db: typing.List[float]
    role: str
    signal_node: typing.Optional[SpectrumTraceSignalNode] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
