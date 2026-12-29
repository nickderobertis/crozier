

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_mcp_tools_changed_properties import EventMcpToolsChangedProperties
from .event_mcp_tools_changed_type import EventMcpToolsChangedType


class EventMcpToolsChanged(UniversalBaseModel):
    type: EventMcpToolsChangedType
    properties: EventMcpToolsChangedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
