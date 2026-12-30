

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .status_result_decision_store_reconciliations_item_baseline_state import (
    StatusResultDecisionStoreReconciliationsItemBaselineState,
)


class StatusResultDecisionStoreReconciliationsItemBaseline(UniversalBaseModel):
    first_covered_sequence: typing.Optional[int] = None
    legacy_effects_without_authority: typing.Optional[int] = None
    state: StatusResultDecisionStoreReconciliationsItemBaselineState
    store_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
