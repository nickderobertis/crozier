

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TaskListTaskInputChecked(UniversalBaseModel):
    text: str
    employee: typing.Optional[int] = pydantic.Field(default=None)
    """
    Employee id to assign this task to (optional).
    """

    checked: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the task is already completed (default false).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
