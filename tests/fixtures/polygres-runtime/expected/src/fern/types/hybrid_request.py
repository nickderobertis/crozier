

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .entity_ref import EntityRef
from .hybrid_request_direction import HybridRequestDirection


class HybridRequest(UniversalBaseModel):
    config: typing.Optional[str] = None
    cursor: typing.Optional[str] = None
    direction: typing.Optional[HybridRequestDirection] = None
    embedding: typing.Optional[typing.List[float]] = None
    filters: typing.Optional[typing.Dict[str, typing.Any]] = None
    limit: typing.Optional[int] = None
    max_depth: typing.Optional[int] = None
    relationship_types: typing.Optional[typing.List[str]] = None
    start: typing.Optional[EntityRef] = None
    text: typing.Optional[str] = None
    use_credits: typing.Optional[bool] = None
    vector_limit: typing.Optional[int] = None
    weights: typing.Optional[typing.Dict[str, typing.Optional[float]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
