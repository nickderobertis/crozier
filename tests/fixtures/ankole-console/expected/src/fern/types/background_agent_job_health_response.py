

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BackgroundAgentJobHealthResponse(UniversalBaseModel):
    agents_at_running_cap: int
    claims24h: typing_extensions.Annotated[int, FieldMetadata(alias="claims_24h"), pydantic.Field(alias="claims_24h")]
    dead_letter_notices24h: typing_extensions.Annotated[
        int, FieldMetadata(alias="dead_letter_notices_24h"), pydantic.Field(alias="dead_letter_notices_24h")
    ]
    execution_failures24h: typing_extensions.Annotated[
        int, FieldMetadata(alias="execution_failures_24h"), pydantic.Field(alias="execution_failures_24h")
    ]
    max_running_per_agent: int
    oldest_queued_seconds: typing.Optional[int] = None
    queued_behind_running_cap: int
    queued_count: int
    running_count: int
    succeeded24h: typing_extensions.Annotated[
        int, FieldMetadata(alias="succeeded_24h"), pydantic.Field(alias="succeeded_24h")
    ]
    successor_seeded24h: typing_extensions.Annotated[
        int, FieldMetadata(alias="successor_seeded_24h"), pydantic.Field(alias="successor_seeded_24h")
    ]
    wakeups24h: typing_extensions.Annotated[
        int, FieldMetadata(alias="wakeups_24h"), pydantic.Field(alias="wakeups_24h")
    ]
    window_seconds: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
