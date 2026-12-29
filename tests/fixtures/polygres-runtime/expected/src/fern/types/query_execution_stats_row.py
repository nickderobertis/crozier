

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QueryExecutionStatsRow(UniversalBaseModel):
    avg_latency_ms: float
    collection_name: str
    completion: str
    latency_bucket: str
    lifecycle_state: str
    query_count: int
    query_kind: str
    strategy: str
    total_candidates: int
    total_expansions: int
    total_filter_candidates: int
    total_rechecks: int
    total_stages: int
    total_visits: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
