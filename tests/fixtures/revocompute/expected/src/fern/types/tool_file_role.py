

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tool_file_role_cardinality import ToolFileRoleCardinality


class ToolFileRole(UniversalBaseModel):
    id: str
    title: str
    type: str
    formats: typing.List[str]
    cardinality: ToolFileRoleCardinality
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
