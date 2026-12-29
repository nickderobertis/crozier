

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .figure_binding import FigureBinding
from .figure_spec import FigureSpec


class SavedFigure(UniversalBaseModel):
    bindings: typing.List[FigureBinding]
    created_at: typing.Optional[dt.datetime] = None
    figure_id: str
    spec: FigureSpec

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
