

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .arp_parameters import ArpParameters
from .task_arp_all_of_action import TaskArpAllOfAction
from .task_arp_all_of_result import TaskArpAllOfResult


class TaskArpAllOf(UniversalBaseModel):
    action: typing.Optional[TaskArpAllOfAction] = pydantic.Field(default=None)
    """
    The arp task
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
