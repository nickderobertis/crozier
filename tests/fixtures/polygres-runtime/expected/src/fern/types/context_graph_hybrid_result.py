

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_graph_hybrid_result_mode import ContextGraphHybridResultMode
from .context_graph_hybrid_result_score_kind import ContextGraphHybridResultScoreKind
from .context_lane import ContextLane
from .context_metric import ContextMetric
from .context_source_identity import ContextSourceIdentity
from .fusion_metadata import FusionMetadata
from .graph_lane import GraphLane


class ContextGraphHybridResult(UniversalBaseModel):
    context: typing.Optional[ContextLane] = None
    fusion: typing.Optional[FusionMetadata] = None
    graph: typing.Optional[GraphLane] = None
    group_rank: typing.Optional[int] = None
    group_value: typing.Optional[str] = None
    metric: typing.Optional[ContextMetric] = None
    mode: ContextGraphHybridResultMode
    point_id: int
    properties: typing.Dict[str, typing.Any]
    rank: int
    score: float
    score_kind: ContextGraphHybridResultScoreKind
    source: ContextSourceIdentity

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
