

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .status_result_decision_store_reconciliations_item_baseline import (
    StatusResultDecisionStoreReconciliationsItemBaseline,
)
from .status_result_decision_store_reconciliations_item_state import StatusResultDecisionStoreReconciliationsItemState


class StatusResultDecisionStoreReconciliationsItem(UniversalBaseModel):
    baseline: StatusResultDecisionStoreReconciliationsItemBaseline
    checked_at: typing.Optional[dt.datetime] = None
    contradictory_decisions: typing.Optional[int] = None
    effects_without_decision: typing.Optional[int] = None
    policy_versions_absent: typing.Optional[int] = None
    policy_versions_damaged: typing.Optional[int] = None
    scope: str
    state: StatusResultDecisionStoreReconciliationsItemState
    through_decision_position: typing.Optional[int] = None
    through_sequence: typing.Optional[int] = None
    unflushed_declared: typing.Optional[int] = None
    unknown_event_coverage: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
