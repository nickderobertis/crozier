

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enrollment_response_data_current_workout_session_status import EnrollmentResponseDataCurrentWorkoutSessionStatus


class EnrollmentResponseDataCurrentWorkoutSession(UniversalBaseModel):
    """
    Current in-progress workout session if any
    """

    id: typing.Optional[str] = None
    week_number: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="weekNumber"), pydantic.Field(alias="weekNumber")
    ] = None
    day_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="dayIndex"), pydantic.Field(alias="dayIndex")
    ] = None
    status: typing.Optional[EnrollmentResponseDataCurrentWorkoutSessionStatus] = None
    started_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    finished_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
