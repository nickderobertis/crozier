

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_event_message_part_removed_aggregate_id import SyncEventMessagePartRemovedAggregateId
from .sync_event_message_part_removed_data import SyncEventMessagePartRemovedData
from .sync_event_message_part_removed_name import SyncEventMessagePartRemovedName
from .sync_event_message_part_removed_type import SyncEventMessagePartRemovedType


class SyncEventMessagePartRemoved(UniversalBaseModel):
    type: SyncEventMessagePartRemovedType
    name: SyncEventMessagePartRemovedName
    id: str
    seq: float
    aggregate_id: typing_extensions.Annotated[
        SyncEventMessagePartRemovedAggregateId, FieldMetadata(alias="aggregateID"), pydantic.Field(alias="aggregateID")
    ]
    data: SyncEventMessagePartRemovedData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
