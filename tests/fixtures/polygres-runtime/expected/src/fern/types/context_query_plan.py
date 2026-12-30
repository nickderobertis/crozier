

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .context_query_plan_kind import ContextQueryPlanKind
from .context_query_plan_vector import ContextQueryPlanVector


class ContextQueryPlan(UniversalBaseModel):
    """
    Immutable JSON query plan compatible with pgContext 0.2.0 builders.
    """

    branch: typing.Optional["ContextQueryPlan"] = None
    branches: typing.Optional[typing.List["ContextQueryPlan"]] = None
    candidates_per_query: typing.Optional[int] = None
    context_point_ids: typing.Optional[typing.List[int]] = None
    filter: typing.Optional[typing.Dict[str, typing.Any]] = None
    formula: typing.Optional[str] = None
    kind: ContextQueryPlanKind
    limit: typing.Optional[int] = None
    max_score: typing.Optional[float] = None
    min_score: typing.Optional[float] = None
    negative_point_ids: typing.Optional[typing.List[int]] = None
    point_ids: typing.Optional[typing.List[int]] = None
    positive_point_ids: typing.Optional[typing.List[int]] = None
    query_vectors: typing.Optional[typing.List[typing.List[float]]] = None
    text: typing.Optional[str] = None
    text_column: typing.Optional[str] = None
    text_query: typing.Optional[str] = None
    vector: typing.Optional[ContextQueryPlanVector] = None
    vector_name: typing.Optional[str] = None
    weight: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ContextQueryPlan)
