

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vertex_build_table_output import VertexBuildTableOutput


class VertexBuildMapModel(UniversalBaseModel):
    vertex_builds: typing.Dict[str, typing.List[VertexBuildTableOutput]]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
