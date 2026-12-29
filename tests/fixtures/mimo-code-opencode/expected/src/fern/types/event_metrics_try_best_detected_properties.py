

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_metrics_try_best_detected_properties_action import EventMetricsTryBestDetectedPropertiesAction
from .event_metrics_try_best_detected_properties_reason import EventMetricsTryBestDetectedPropertiesReason


class EventMetricsTryBestDetectedProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    reason: EventMetricsTryBestDetectedPropertiesReason
    provider: str
    model_id: str
    count: int
    similarity: typing.Optional[float] = None
    action: typing.Optional[EventMetricsTryBestDetectedPropertiesAction] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
