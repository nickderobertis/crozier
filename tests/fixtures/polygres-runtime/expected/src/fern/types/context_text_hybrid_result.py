

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_metric import ContextMetric
from .context_source_identity import ContextSourceIdentity
from .context_text_hybrid_result_score_kind import ContextTextHybridResultScoreKind


class ContextTextHybridResult(UniversalBaseModel):
    group_rank: typing.Optional[int] = None
    group_value: typing.Optional[str] = None
    metric: typing.Optional[ContextMetric] = None
    point_id: int
    properties: typing.Dict[str, typing.Any]
    rank: int
    rrf_k: int
    score: float
    score_kind: ContextTextHybridResultScoreKind
    source: ContextSourceIdentity

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
