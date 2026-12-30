

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WatcherStatus(UniversalBaseModel):
    folder: str
    active: bool
    ready_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="readyAt"), pydantic.Field(alias="readyAt")
    ] = None
    events_seen: typing_extensions.Annotated[int, FieldMetadata(alias="eventsSeen"), pydantic.Field(alias="eventsSeen")]
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
