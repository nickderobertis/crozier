

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.watch_event import WatchEvent
from ...types.watcher_status import WatcherStatus


class GetWatchEventsResponse(UniversalBaseModel):
    events: typing.List[WatchEvent]
    high_watermark: typing_extensions.Annotated[
        int, FieldMetadata(alias="highWatermark"), pydantic.Field(alias="highWatermark")
    ]
    watchers: typing.List[WatcherStatus]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
