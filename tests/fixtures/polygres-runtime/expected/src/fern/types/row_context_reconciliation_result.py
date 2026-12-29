

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .row_context_error import RowContextError
from .row_context_reconciliation_result_status import RowContextReconciliationResultStatus


class RowContextReconciliationResult(UniversalBaseModel):
    collection_id: str
    error: typing.Optional[RowContextError] = None
    operation_id: typing.Optional[str] = None
    operation_status: typing.Optional[str] = None
    retry_until: typing.Optional[str] = None
    status: RowContextReconciliationResultStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
