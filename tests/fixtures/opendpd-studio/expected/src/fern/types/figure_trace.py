

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .figure_trace_dash import FigureTraceDash


class FigureTrace(UniversalBaseModel):
    color: typing.Optional[str] = None
    dash: typing.Optional[FigureTraceDash] = None
    run_id: str
    trace_name: str
    visible: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
