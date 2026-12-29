

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .arp_parameters import ArpParameters
from .task_arp_all_of_result import TaskArpAllOfResult
from .task_state import TaskState


class TaskArp(UniversalBaseModel):
    """
    Execute an arp request for an address or address range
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

    parameters: typing.Optional[ArpParameters] = None
    result: typing.Optional[TaskArpAllOfResult] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
