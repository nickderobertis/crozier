

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .view_port import ViewPort


class GraphData(UniversalBaseModel):
    nodes: typing.List[typing.Dict[str, typing.Any]]
    edges: typing.List[typing.Dict[str, typing.Any]]
    viewport: typing.Optional[ViewPort] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
