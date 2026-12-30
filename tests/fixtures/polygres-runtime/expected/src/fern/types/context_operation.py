

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_operation_failure import ContextOperationFailure
from .context_operation_kind import ContextOperationKind
from .context_operation_status import ContextOperationStatus


class ContextOperation(UniversalBaseModel):
    attempts: int
    collection_id: typing.Optional[str] = None
    created_at: dt.datetime
    error: typing.Optional[ContextOperationFailure] = None
    finished_at: typing.Optional[dt.datetime] = None
    id: str
    kind: ContextOperationKind
    processed_units: int
    retry_until: dt.datetime
    stage: str
    started_at: typing.Optional[dt.datetime] = None
    status: ContextOperationStatus
    total_units: typing.Optional[int] = None
    updated_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
