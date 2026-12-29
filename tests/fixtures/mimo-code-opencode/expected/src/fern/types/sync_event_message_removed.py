

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_event_message_removed_aggregate_id import SyncEventMessageRemovedAggregateId
from .sync_event_message_removed_data import SyncEventMessageRemovedData
from .sync_event_message_removed_name import SyncEventMessageRemovedName
from .sync_event_message_removed_type import SyncEventMessageRemovedType


class SyncEventMessageRemoved(UniversalBaseModel):
    type: SyncEventMessageRemovedType
    name: SyncEventMessageRemovedName
    id: str
    seq: float
    aggregate_id: typing_extensions.Annotated[
        SyncEventMessageRemovedAggregateId, FieldMetadata(alias="aggregateID"), pydantic.Field(alias="aggregateID")
    ]
    data: SyncEventMessageRemovedData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
