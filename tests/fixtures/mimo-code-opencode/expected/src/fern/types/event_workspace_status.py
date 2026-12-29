

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_workspace_status_properties import EventWorkspaceStatusProperties
from .event_workspace_status_type import EventWorkspaceStatusType


class EventWorkspaceStatus(UniversalBaseModel):
    type: EventWorkspaceStatusType
    properties: EventWorkspaceStatusProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
