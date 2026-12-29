

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_session_try_best_detected_properties_evidence import EventSessionTryBestDetectedPropertiesEvidence
from .event_session_try_best_detected_properties_reason import EventSessionTryBestDetectedPropertiesReason


class EventSessionTryBestDetectedProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    agent_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="agentID"), pydantic.Field(alias="agentID")
    ] = None
    provider_id: typing_extensions.Annotated[str, FieldMetadata(alias="providerID"), pydantic.Field(alias="providerID")]
    model_id: typing_extensions.Annotated[str, FieldMetadata(alias="modelID"), pydantic.Field(alias="modelID")]
    reason: EventSessionTryBestDetectedPropertiesReason
    evidence: EventSessionTryBestDetectedPropertiesEvidence

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
