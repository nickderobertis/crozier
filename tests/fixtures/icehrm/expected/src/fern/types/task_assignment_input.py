

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TaskAssignmentInput(UniversalBaseModel):
    """
    Assigns a task (by 0-based index into `tasks`) to an employee. Applied on top of any inline `employee` set on the task itself.
    """

    task: int = pydantic.Field()
    """
    0-based index of the task in the `tasks` array.
    """

    employee: int = pydantic.Field()
    """
    Employee id to assign the task to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
