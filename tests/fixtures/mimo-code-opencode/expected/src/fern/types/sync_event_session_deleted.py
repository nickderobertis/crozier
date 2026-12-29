

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_event_session_deleted_aggregate_id import SyncEventSessionDeletedAggregateId
from .sync_event_session_deleted_data import SyncEventSessionDeletedData
from .sync_event_session_deleted_name import SyncEventSessionDeletedName
from .sync_event_session_deleted_type import SyncEventSessionDeletedType


class SyncEventSessionDeleted(UniversalBaseModel):
    type: SyncEventSessionDeletedType
    name: SyncEventSessionDeletedName
    id: str
    seq: float
    aggregate_id: typing_extensions.Annotated[
        SyncEventSessionDeletedAggregateId, FieldMetadata(alias="aggregateID"), pydantic.Field(alias="aggregateID")
    ]
    data: SyncEventSessionDeletedData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
