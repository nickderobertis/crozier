

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .figure_source_signal_node import FigureSourceSignalNode


class FigureSource(UniversalBaseModel):
    kind: str
    role: str
    run_id: str
    signal_node: typing.Optional[FigureSourceSignalNode] = None
    source: str
    trace_name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
