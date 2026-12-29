

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_writer_cache_perf_properties_status import EventWriterCachePerfPropertiesStatus


class EventWriterCachePerfProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    writer_actor_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="writerActorID"), pydantic.Field(alias="writerActorID")
    ]
    status: EventWriterCachePerfPropertiesStatus
    total_input_tokens: float
    cache_read_tokens: float
    cache_write_tokens: float
    cache_hit_rate: float
    num_llm_calls: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
