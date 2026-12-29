

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_list_assignees_item_status import TaskListAssigneesItemStatus


class TaskListAssigneesItem(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    status: typing.Optional[TaskListAssigneesItemStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
