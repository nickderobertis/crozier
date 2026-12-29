

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_metrics_tool_call_properties import EventMetricsToolCallProperties
from .event_metrics_tool_call_type import EventMetricsToolCallType


class EventMetricsToolCall(UniversalBaseModel):
    type: EventMetricsToolCallType
    properties: EventMetricsToolCallProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
