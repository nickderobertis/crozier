

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_writer_cache_perf_properties import EventWriterCachePerfProperties
from .event_writer_cache_perf_type import EventWriterCachePerfType


class EventWriterCachePerf(UniversalBaseModel):
    type: EventWriterCachePerfType
    properties: EventWriterCachePerfProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
