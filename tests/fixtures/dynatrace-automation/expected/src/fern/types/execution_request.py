

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .execution_request_state import ExecutionRequestState


class ExecutionRequest(UniversalBaseModel):
    id: typing.Optional[str] = None
    workflow: typing.Optional[str] = pydantic.Field(default=None)
    """
    Executed Workflow
    """

    state: typing.Optional[ExecutionRequestState] = pydantic.Field(default=None)
    """
    * `RUNNING` - RUNNING
    * `SUCCESS` - SUCCESS
    * `ERROR` - ERROR
    * `WAITING` - WAITING
    * `IDLE` - IDLE
    * `PAUSED` - PAUSED
    * `DELAYED` - DELAYED
    * `CANCELLED` - CANCELLED
    """

    state_info: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stateInfo"), pydantic.Field(alias="stateInfo")
    ] = None
    input: typing.Optional[typing.Dict[str, typing.Any]] = None
    params: typing.Optional[typing.Dict[str, typing.Any]] = None
    started_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    ended_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="endedAt"), pydantic.Field(alias="endedAt")
    ] = None
    trigger: typing.Optional[str] = None
    schedule: typing.Optional[str] = None
    event_trigger: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="eventTrigger"), pydantic.Field(alias="eventTrigger")
    ] = None
    user: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
