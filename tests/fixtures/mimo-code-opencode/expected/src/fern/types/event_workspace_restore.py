

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_workspace_restore_properties import EventWorkspaceRestoreProperties
from .event_workspace_restore_type import EventWorkspaceRestoreType


class EventWorkspaceRestore(UniversalBaseModel):
    type: EventWorkspaceRestoreType
    properties: EventWorkspaceRestoreProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
