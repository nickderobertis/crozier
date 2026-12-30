

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .task_execution_position import TaskExecutionPosition
from .task_execution_state import TaskExecutionState


class TaskExecution(UniversalBaseModel):
    id: typing.Optional[str] = None
    execution: typing.Optional[str] = pydantic.Field(default=None)
    """
    Parent execution
    """

    name: str
    state: typing.Optional[TaskExecutionState] = pydantic.Field(default=None)
    """
    * `WAITING` - WAITING
    * `RUNNING` - RUNNING
    * `SUCCESS` - SUCCESS
    * `ERROR` - ERROR
    """

    state_info: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stateInfo"), pydantic.Field(alias="stateInfo")
    ] = None
    input: typing.Optional[typing.Dict[str, typing.Any]] = None
    started_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    ended_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="endedAt"), pydantic.Field(alias="endedAt")
    ] = None
    runtime: typing.Optional[int] = pydantic.Field(default=None)
    """
    Calculate the runtime of an exection in seconds.
    If the Execution is not ended, runtime is calculated until now.
    """

    position: typing.Optional[TaskExecutionPosition] = None
    conditions: typing.Optional[typing.Dict[str, typing.Any]] = None
    predecessors: typing.Optional[typing.List[str]] = None
    active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether task is active
    """

    result: typing.Optional[typing.Any] = None
    condition_results: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="conditionResults"),
        pydantic.Field(alias="conditionResults"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
