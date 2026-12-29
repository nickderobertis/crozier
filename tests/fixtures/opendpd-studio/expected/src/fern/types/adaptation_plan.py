

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .adaptation_entry import AdaptationEntry
from .adaptation_plan_protocol_id import AdaptationPlanProtocolId
from .adaptation_plan_tasks_item import AdaptationPlanTasksItem
from .condition_set import ConditionSet
from .target_rule import TargetRule


class AdaptationPlan(UniversalBaseModel):
    """
    Pre-registered: ``plan_sha256`` covers everything but ``created_at`` and itself.
    """

    budgets: typing.Optional[typing.List[int]] = None
    condition_set: ConditionSet
    created_at: typing.Optional[dt.datetime] = None
    device: typing.Optional[str] = None
    entries: typing.List[AdaptationEntry]
    metric_profile_id: typing.Optional[str] = None
    plan_sha256: typing.Optional[str] = None
    protocol_id: typing.Optional[AdaptationPlanProtocolId] = None
    schema_version: typing.Optional[int] = None
    seeds: typing.Optional[typing.List[int]] = None
    target: typing.Optional[TargetRule] = None
    tasks: typing.Optional[typing.List[AdaptationPlanTasksItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
