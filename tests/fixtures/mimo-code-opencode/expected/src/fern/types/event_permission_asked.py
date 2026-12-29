

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_permission_asked_type import EventPermissionAskedType
from .permission_request import PermissionRequest


class EventPermissionAsked(UniversalBaseModel):
    type: EventPermissionAskedType
    properties: PermissionRequest

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
