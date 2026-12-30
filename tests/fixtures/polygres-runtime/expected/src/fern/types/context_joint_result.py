

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_joint_result_score_kind import ContextJointResultScoreKind
from .context_lane import ContextLane
from .context_source_identity import ContextSourceIdentity
from .joint_graph_lane import JointGraphLane
from .joint_score_breakdown import JointScoreBreakdown
from .lexical_lane import LexicalLane


class ContextJointResult(UniversalBaseModel):
    baseline_rank: typing.Optional[int] = None
    context: ContextLane
    graph: typing.Optional[JointGraphLane] = None
    group_rank: typing.Optional[int] = None
    group_value: typing.Optional[str] = None
    introduced_by_graph: bool
    lexical: typing.Optional[LexicalLane] = None
    metric: typing.Optional[typing.Any] = None
    point_id: int
    properties: typing.Dict[str, typing.Any]
    rank: int
    rank_lift: typing.Optional[int] = None
    score: float
    score_breakdown: JointScoreBreakdown
    score_kind: ContextJointResultScoreKind
    source: ContextSourceIdentity

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
