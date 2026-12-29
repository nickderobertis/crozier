

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CollectionLimits(UniversalBaseModel):
    max_candidate_budget: typing.Optional[int] = None
    max_dimensions: typing.Optional[int] = None
    max_filter_nodes: typing.Optional[int] = None
    max_index_memory_bytes: typing.Optional[int] = None
    max_points: typing.Optional[int] = None
    max_search_limit: typing.Optional[int] = None
    max_vectors: typing.Optional[int] = None
    query_timeout_ms: typing.Optional[int] = None
    strict_mode: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
