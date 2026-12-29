

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ping_parameters import PingParameters
from .task_ping_all_of_action import TaskPingAllOfAction
from .task_ping_all_of_result import TaskPingAllOfResult


class TaskPingAllOf(UniversalBaseModel):
    action: typing.Optional[TaskPingAllOfAction] = pydantic.Field(default=None)
    """
    The ping task
    """

    parameters: typing.Optional[PingParameters] = None
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Dns name or ip address to ping - deprecated, please use parameters
    """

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
