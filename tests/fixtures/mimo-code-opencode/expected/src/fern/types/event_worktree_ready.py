

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_worktree_ready_properties import EventWorktreeReadyProperties
from .event_worktree_ready_type import EventWorktreeReadyType


class EventWorktreeReady(UniversalBaseModel):
    type: EventWorktreeReadyType
    properties: EventWorktreeReadyProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
