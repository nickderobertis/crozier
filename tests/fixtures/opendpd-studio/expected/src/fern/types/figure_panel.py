

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .figure_panel_kind import FigurePanelKind
from .figure_panel_signal_node import FigurePanelSignalNode
from .figure_trace import FigureTrace


class FigurePanel(UniversalBaseModel):
    cursor_x: typing.Optional[float] = None
    kind: typing.Optional[FigurePanelKind] = None
    show_bands: typing.Optional[bool] = None
    signal_node: typing.Optional[FigurePanelSignalNode] = None
    traces: typing.List[FigureTrace]
    x_range: typing.Optional[typing.List[typing.Any]] = None
    y_range: typing.Optional[typing.List[typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
