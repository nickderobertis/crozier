

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .collection_status_response_point_reconciliation_status import CollectionStatusResponsePointReconciliationStatus
from .collection_status_response_serving_status import CollectionStatusResponseServingStatus
from .collection_status_response_status import CollectionStatusResponseStatus
from .context_collection_vector import ContextCollectionVector
from .context_operation import ContextOperation


class CollectionStatusResponse(UniversalBaseModel):
    active_operation: typing.Optional[ContextOperation] = None
    collection_id: str
    collection_name: str
    last_error_code: typing.Optional[str] = None
    last_error_stage: typing.Optional[str] = None
    last_reconciled_at: typing.Optional[dt.datetime] = None
    mapped_point_count: typing.Optional[int] = None
    point_reconciliation_status: CollectionStatusResponsePointReconciliationStatus
    request_id: str
    serving_status: CollectionStatusResponseServingStatus
    status: CollectionStatusResponseStatus
    updated_at: dt.datetime
    vectors: typing.List[ContextCollectionVector]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
