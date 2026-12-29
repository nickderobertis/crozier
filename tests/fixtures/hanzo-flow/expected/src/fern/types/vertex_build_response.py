

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VertexBuildResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    inactivated_vertices: typing.Optional[typing.List[str]] = None
    next_vertices_ids: typing.Optional[typing.List[str]] = None
    top_level_vertices: typing.Optional[typing.List[str]] = None
    valid: bool
    params: typing.Optional[typing.Any] = None
    data: typing.Dict[str, typing.Any]
    timestamp: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
