

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_session_retry_attempt_properties_kind import EventSessionRetryAttemptPropertiesKind
from .event_session_retry_attempt_properties_phase import EventSessionRetryAttemptPropertiesPhase
from .event_session_retry_attempt_properties_scope import EventSessionRetryAttemptPropertiesScope


class EventSessionRetryAttemptProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    message_id: typing_extensions.Annotated[str, FieldMetadata(alias="messageID"), pydantic.Field(alias="messageID")]
    attempt: int
    phase_attempt: typing_extensions.Annotated[
        int, FieldMetadata(alias="phaseAttempt"), pydantic.Field(alias="phaseAttempt")
    ]
    max_attempts: typing_extensions.Annotated[
        int, FieldMetadata(alias="maxAttempts"), pydantic.Field(alias="maxAttempts")
    ]
    phase: EventSessionRetryAttemptPropertiesPhase
    kind: EventSessionRetryAttemptPropertiesKind
    scope: EventSessionRetryAttemptPropertiesScope
    reason: str
    next_delay_ms: typing_extensions.Annotated[
        int, FieldMetadata(alias="nextDelayMs"), pydantic.Field(alias="nextDelayMs")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
