

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_file_watcher_updated_properties import EventFileWatcherUpdatedProperties
from .event_file_watcher_updated_type import EventFileWatcherUpdatedType


class EventFileWatcherUpdated(UniversalBaseModel):
    type: EventFileWatcherUpdatedType
    properties: EventFileWatcherUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
