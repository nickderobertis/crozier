

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_try_best_detected_properties_evidence_action import (
    EventSessionTryBestDetectedPropertiesEvidenceAction,
)


class EventSessionTryBestDetectedPropertiesEvidence(UniversalBaseModel):
    tool: str
    path: typing.Optional[str] = None
    command: typing.Optional[str] = None
    count: int
    similarity: typing.Optional[float] = None
    action: typing.Optional[EventSessionTryBestDetectedPropertiesEvidenceAction] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
