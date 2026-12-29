

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .check_http_parameters import CheckHttpParameters
from .task_check_http_all_of_result import TaskCheckHttpAllOfResult
from .task_state import TaskState


class TaskCheckHttp(UniversalBaseModel):
    """
    Do a http request with proxy settings. If no proxy is defined, the system proxy settings are used
    """

    action: str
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

    parameters: typing.Optional[CheckHttpParameters] = None
    result: typing.Optional[TaskCheckHttpAllOfResult] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
