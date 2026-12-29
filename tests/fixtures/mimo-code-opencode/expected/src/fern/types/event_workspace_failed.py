

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_workspace_failed_properties import EventWorkspaceFailedProperties
from .event_workspace_failed_type import EventWorkspaceFailedType


class EventWorkspaceFailed(UniversalBaseModel):
    type: EventWorkspaceFailedType
    properties: EventWorkspaceFailedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
