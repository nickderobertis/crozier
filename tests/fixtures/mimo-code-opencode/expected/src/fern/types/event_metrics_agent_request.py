

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_metrics_agent_request_properties import EventMetricsAgentRequestProperties
from .event_metrics_agent_request_type import EventMetricsAgentRequestType


class EventMetricsAgentRequest(UniversalBaseModel):
    type: EventMetricsAgentRequestType
    properties: EventMetricsAgentRequestProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
