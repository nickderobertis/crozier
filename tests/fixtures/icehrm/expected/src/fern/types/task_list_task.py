

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .employee_ref import EmployeeRef


class TaskListTask(UniversalBaseModel):
    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    0-based position of the task within the list.
    """

    text: typing.Optional[str] = None
    checked: typing.Optional[bool] = None
    employee: typing.Optional[EmployeeRef] = pydantic.Field(default=None)
    """
    The assigned employee, or null when unassigned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
