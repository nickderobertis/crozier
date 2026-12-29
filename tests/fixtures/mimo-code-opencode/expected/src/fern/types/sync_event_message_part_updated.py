

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_event_message_part_updated_aggregate_id import SyncEventMessagePartUpdatedAggregateId
from .sync_event_message_part_updated_data import SyncEventMessagePartUpdatedData
from .sync_event_message_part_updated_name import SyncEventMessagePartUpdatedName
from .sync_event_message_part_updated_type import SyncEventMessagePartUpdatedType


class SyncEventMessagePartUpdated(UniversalBaseModel):
    type: SyncEventMessagePartUpdatedType
    name: SyncEventMessagePartUpdatedName
    id: str
    seq: float
    aggregate_id: typing_extensions.Annotated[
        SyncEventMessagePartUpdatedAggregateId, FieldMetadata(alias="aggregateID"), pydantic.Field(alias="aggregateID")
    ]
    data: SyncEventMessagePartUpdatedData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
