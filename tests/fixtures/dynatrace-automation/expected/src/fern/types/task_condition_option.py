

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .task_condition_option_else import TaskConditionOptionElse
from .task_condition_option_states_value import TaskConditionOptionStatesValue


class TaskConditionOption(UniversalBaseModel):
    states: typing.Optional[typing.Dict[str, TaskConditionOptionStatesValue]] = None
    custom: typing.Optional[str] = None
    else_: typing_extensions.Annotated[
        typing.Optional[TaskConditionOptionElse], FieldMetadata(alias="else"), pydantic.Field(alias="else")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
