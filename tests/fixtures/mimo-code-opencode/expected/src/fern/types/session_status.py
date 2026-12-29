

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .session_status_retry_phase import SessionStatusRetryPhase
from .session_status_retry_scope import SessionStatusRetryScope


class SessionStatus_Idle(UniversalBaseModel):
    type: typing.Literal["idle"] = "idle"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SessionStatus_Retry(UniversalBaseModel):
    type: typing.Literal["retry"] = "retry"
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


class SessionStatus_Notice(UniversalBaseModel):
    type: typing.Literal["notice"] = "notice"
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SessionStatus_Busy(UniversalBaseModel):
    type: typing.Literal["busy"] = "busy"
    message: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SessionStatus = typing_extensions.Annotated[
    typing.Union[SessionStatus_Idle, SessionStatus_Retry, SessionStatus_Notice, SessionStatus_Busy],
    pydantic.Field(discriminator="type"),
]
