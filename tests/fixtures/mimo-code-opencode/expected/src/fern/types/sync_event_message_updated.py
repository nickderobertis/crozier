

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_event_message_updated_aggregate_id import SyncEventMessageUpdatedAggregateId
from .sync_event_message_updated_data import SyncEventMessageUpdatedData
from .sync_event_message_updated_name import SyncEventMessageUpdatedName
from .sync_event_message_updated_type import SyncEventMessageUpdatedType


class SyncEventMessageUpdated(UniversalBaseModel):
    type: SyncEventMessageUpdatedType
    name: SyncEventMessageUpdatedName
    id: str
    seq: float
    aggregate_id: typing_extensions.Annotated[
        SyncEventMessageUpdatedAggregateId, FieldMetadata(alias="aggregateID"), pydantic.Field(alias="aggregateID")
    ]
    data: SyncEventMessageUpdatedData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
