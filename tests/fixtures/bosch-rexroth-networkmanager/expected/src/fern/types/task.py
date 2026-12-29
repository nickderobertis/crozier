

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_state import TaskState


class Task(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The temporary id of a task
    """

    state: typing.Optional[TaskState] = None
    progress: typing.Optional[int] = pydantic.Field(default=None)
    """
    Progress of the task
    """

    eta: typing.Optional[str] = pydantic.Field(default=None)
    """
    ETA in RFC 3339 format
    """

    action: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
