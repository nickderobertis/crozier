

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_event_session_updated_data_info import SyncEventSessionUpdatedDataInfo


class SyncEventSessionUpdatedData(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    previous_revision: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="previousRevision"), pydantic.Field(alias="previousRevision")
    ] = None
    info: SyncEventSessionUpdatedDataInfo

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
