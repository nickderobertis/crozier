

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_event_session_created_aggregate_id import SyncEventSessionCreatedAggregateId
from .sync_event_session_created_data import SyncEventSessionCreatedData
from .sync_event_session_created_name import SyncEventSessionCreatedName
from .sync_event_session_created_type import SyncEventSessionCreatedType


class SyncEventSessionCreated(UniversalBaseModel):
    type: SyncEventSessionCreatedType
    name: SyncEventSessionCreatedName
    id: str
    seq: float
    aggregate_id: typing_extensions.Annotated[
        SyncEventSessionCreatedAggregateId, FieldMetadata(alias="aggregateID"), pydantic.Field(alias="aggregateID")
    ]
    data: SyncEventSessionCreatedData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
