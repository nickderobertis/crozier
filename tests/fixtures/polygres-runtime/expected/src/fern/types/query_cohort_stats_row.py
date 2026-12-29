

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QueryCohortStatsRow(UniversalBaseModel):
    avg_latency_ms: float
    avg_recall_achieved: typing.Optional[float] = None
    avg_recall_threshold: typing.Optional[float] = None
    cohort: str
    collection_name: str
    latency_bucket: str
    lifecycle_state: str
    query_count: int
    query_kind: str
    status: str
    total_candidates: typing.Optional[int] = None
    total_results: int
    total_rows_pruned: int
    total_rows_rechecked: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
