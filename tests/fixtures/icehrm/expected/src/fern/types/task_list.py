

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .employee_ref import EmployeeRef
from .task_list_assignees_item import TaskListAssigneesItem
from .task_list_status import TaskListStatus
from .task_list_task import TaskListTask


class TaskList(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    type: typing.Optional[str] = None
    status: typing.Optional[TaskListStatus] = None
    owner: typing.Optional[EmployeeRef] = None
    can_owner_edit: typing.Optional[int] = None
    can_assignees_edit: typing.Optional[int] = None
    document_link: typing.Optional[str] = pydantic.Field(default=None)
    """
    Editor-document link for the task list.
    """

    assignees: typing.Optional[typing.List[TaskListAssigneesItem]] = pydantic.Field(default=None)
    """
    Distinct employees with at least one assigned task.
    """

    tasks: typing.Optional[typing.List[TaskListTask]] = pydantic.Field(default=None)
    """
    Present on single-item responses (omitted from list responses).
    """

    created: typing.Optional[str] = None
    updated: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
