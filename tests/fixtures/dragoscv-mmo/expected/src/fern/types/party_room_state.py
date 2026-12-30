

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PartyRoomState(UniversalBaseModel):
    file_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fileId"), pydantic.Field(alias="fileId")
    ] = None
    title: typing.Optional[str] = None
    playing: bool
    time_sec: typing_extensions.Annotated[float, FieldMetadata(alias="timeSec"), pydantic.Field(alias="timeSec")]
    last_updated_ms: typing_extensions.Annotated[
        int, FieldMetadata(alias="lastUpdatedMs"), pydantic.Field(alias="lastUpdatedMs")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
