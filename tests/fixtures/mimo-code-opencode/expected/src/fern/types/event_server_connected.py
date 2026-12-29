

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_server_connected_properties import EventServerConnectedProperties
from .event_server_connected_type import EventServerConnectedType


class EventServerConnected(UniversalBaseModel):
    type: EventServerConnectedType
    properties: EventServerConnectedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
