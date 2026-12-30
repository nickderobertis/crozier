

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .status_result_decision_store_reconciliations_item import StatusResultDecisionStoreReconciliationsItem
from .status_result_decision_store_store import StatusResultDecisionStoreStore


class StatusResultDecisionStore(UniversalBaseModel):
    """
    The decision authority this daemon composed and what its last reconciliation of each scope found; counts and cursors are null, never zero, when it has not run (article 2).
    """

    reconciliations: typing.List[StatusResultDecisionStoreReconciliationsItem]
    store: StatusResultDecisionStoreStore

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
