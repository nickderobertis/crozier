

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .check_http_parameters import CheckHttpParameters
from .task_check_http_all_of_action import TaskCheckHttpAllOfAction
from .task_check_http_all_of_result import TaskCheckHttpAllOfResult


class TaskCheckHttpAllOf(UniversalBaseModel):
    action: typing.Optional[TaskCheckHttpAllOfAction] = pydantic.Field(default=None)
    """
    The proxy test task.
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
