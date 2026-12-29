

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .figure_panel import FigurePanel
from .figure_spec_mode import FigureSpecMode
from .figure_spec_version import FigureSpecVersion
from .figure_spec_width import FigureSpecWidth


class FigureSpec(UniversalBaseModel):
    mode: typing.Optional[FigureSpecMode] = None
    panels: typing.List[FigurePanel]
    profiles: typing.Dict[str, typing.Any]
    reference_run_id: str
    title: str
    version: typing.Optional[FigureSpecVersion] = None
    width: typing.Optional[FigureSpecWidth] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
