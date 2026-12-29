

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_metrics_tool_call_properties_tool_call_status import EventMetricsToolCallPropertiesToolCallStatus


class EventMetricsToolCallProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    tool_name: str
    input_bytes: float
    output_bytes: float
    tool_call_id: str
    tool_call_status: EventMetricsToolCallPropertiesToolCallStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
