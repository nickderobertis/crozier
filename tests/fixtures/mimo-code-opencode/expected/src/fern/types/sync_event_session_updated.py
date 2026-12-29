

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_event_session_updated_aggregate_id import SyncEventSessionUpdatedAggregateId
from .sync_event_session_updated_data import SyncEventSessionUpdatedData
from .sync_event_session_updated_name import SyncEventSessionUpdatedName
from .sync_event_session_updated_type import SyncEventSessionUpdatedType


class SyncEventSessionUpdated(UniversalBaseModel):
    type: SyncEventSessionUpdatedType
    name: SyncEventSessionUpdatedName
    id: str
    seq: float
    aggregate_id: typing_extensions.Annotated[
        SyncEventSessionUpdatedAggregateId, FieldMetadata(alias="aggregateID"), pydantic.Field(alias="aggregateID")
    ]
    data: SyncEventSessionUpdatedData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
