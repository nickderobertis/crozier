

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .action_execution_state import ActionExecutionState


class ActionExecution(UniversalBaseModel):
    id: typing.Optional[str] = None
    task_exe: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="taskExe"),
        pydantic.Field(alias="taskExe", description="Parent task execution"),
    ] = None
    """
    Parent task execution
    """

    state: typing.Optional[ActionExecutionState] = pydantic.Field(default=None)
    """
    * `WAITING` - WAITING
    * `RUNNING` - RUNNING
    * `SUSPENDED` - SUSPENDED
    * `SUCCESS` - SUCCESS
    * `ERROR` - ERROR
    """

    state_info: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stateInfo"), pydantic.Field(alias="stateInfo")
    ] = None
    input: typing.Optional[typing.Dict[str, typing.Any]] = None
    result: typing.Optional[typing.Any] = None
    started_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    ended_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="endedAt"), pydantic.Field(alias="endedAt")
    ] = None
    runtime: typing.Optional[int] = None
    action_execution_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="actionExecutionId"), pydantic.Field(alias="actionExecutionId")
    ] = None
    attempt: typing.Optional[int] = None
    loop_item: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="loopItem"), pydantic.Field(alias="loopItem")
    ] = None
    action: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
