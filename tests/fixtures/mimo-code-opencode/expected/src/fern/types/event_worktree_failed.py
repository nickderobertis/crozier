

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_worktree_failed_properties import EventWorktreeFailedProperties
from .event_worktree_failed_type import EventWorktreeFailedType


class EventWorktreeFailed(UniversalBaseModel):
    type: EventWorktreeFailedType
    properties: EventWorktreeFailedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
