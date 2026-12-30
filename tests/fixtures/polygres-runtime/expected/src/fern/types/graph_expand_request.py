

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .entity_ref import EntityRef
from .graph_expand_request_direction import GraphExpandRequestDirection
from .graph_table_ref import GraphTableRef


class GraphExpandRequest(UniversalBaseModel):
    cursor: typing.Optional[str] = None
    direction: typing.Optional[GraphExpandRequestDirection] = None
    filters: typing.Optional[typing.Dict[str, typing.Any]] = None
    limit: typing.Optional[int] = None
    max_depth: typing.Optional[int] = None
    relationship_types: typing.Optional[typing.List[str]] = None
    start: EntityRef
    target_table: typing.Optional[GraphTableRef] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
