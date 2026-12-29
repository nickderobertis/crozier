

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_task_created_properties_task_status import EventTaskCreatedPropertiesTaskStatus


class EventTaskCreatedPropertiesTask(UniversalBaseModel):
    id: str
    session_id: str
    parent_task_id: typing.Optional[str] = None
    status: EventTaskCreatedPropertiesTaskStatus
    summary: str
    owner: typing.Optional[str] = None
    created_at: float
    last_event_at: float
    ended_at: typing.Optional[float] = None
    cleanup_after: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
