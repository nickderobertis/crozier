

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_status import TaskStatus
from .task_tag import TaskTag
from .user import User


class TaskFull(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    user: typing.Optional[User] = None
    executor: typing.Optional[User] = None
    responde: typing.Optional[User] = None
    status: typing.Optional[TaskStatus] = None
    priority: typing.Optional[int] = None
    startline: typing.Optional[dt.datetime] = None
    deadline: typing.Optional[dt.datetime] = None
    labor_hours: typing.Optional[int] = None
    labor_hours_spent: typing.Optional[int] = None
    tags_expanded: typing.Optional[typing.List[TaskTag]] = None
    prev_tasks: typing.Optional[typing.List[int]] = None
    next_tasks: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
