

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workout_session_status import WorkoutSessionStatus


class WorkoutSession(UniversalBaseModel):
    """
    A workout session tracking lifecycle
    """

    id: typing.Optional[str] = None
    user_program_state_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userProgramStateId"), pydantic.Field(alias="userProgramStateId")
    ] = None
    week_number: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="weekNumber"), pydantic.Field(alias="weekNumber")
    ] = None
    day_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="dayIndex"), pydantic.Field(alias="dayIndex")
    ] = None
    status: typing.Optional[WorkoutSessionStatus] = None
    started_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    finished_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
