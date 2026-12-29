

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ping_parameters import PingParameters
from .task_ping_all_of_result import TaskPingAllOfResult
from .task_state import TaskState


class TaskPing(UniversalBaseModel):
    """
    Execute a ping from the server
    """

    action: str
    address: str = pydantic.Field()
    """
    Dns name or ip address to ping - deprecated, please use parameters
    """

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

    parameters: typing.Optional[PingParameters] = None
    interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    Seconds between sending ping requests - deprecated, please use parameters
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of ping retries - deprecated, please use parameters
    """

    result: typing.Optional[TaskPingAllOfResult] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
