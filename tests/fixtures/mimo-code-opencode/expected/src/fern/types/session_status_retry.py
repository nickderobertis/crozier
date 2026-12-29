

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .session_status_retry_phase import SessionStatusRetryPhase
from .session_status_retry_scope import SessionStatusRetryScope


class SessionStatusRetry(UniversalBaseModel):
    attempt: float
    phase_attempt: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="phaseAttempt"), pydantic.Field(alias="phaseAttempt")
    ] = None
    message: str
    next: float
    phase: typing.Optional[SessionStatusRetryPhase] = None
    scope: typing.Optional[SessionStatusRetryScope] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
