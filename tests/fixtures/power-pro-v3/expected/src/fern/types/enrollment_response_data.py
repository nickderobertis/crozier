

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enrollment_response_data_current_workout_session import EnrollmentResponseDataCurrentWorkoutSession
from .enrollment_response_data_cycle_status import EnrollmentResponseDataCycleStatus
from .enrollment_response_data_enrollment_status import EnrollmentResponseDataEnrollmentStatus
from .enrollment_response_data_program import EnrollmentResponseDataProgram
from .enrollment_response_data_state import EnrollmentResponseDataState
from .enrollment_response_data_week_status import EnrollmentResponseDataWeekStatus


class EnrollmentResponseData(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    program: typing.Optional[EnrollmentResponseDataProgram] = None
    state: typing.Optional[EnrollmentResponseDataState] = None
    enrollment_status: typing_extensions.Annotated[
        typing.Optional[EnrollmentResponseDataEnrollmentStatus],
        FieldMetadata(alias="enrollmentStatus"),
        pydantic.Field(alias="enrollmentStatus", description="Overall enrollment state"),
    ] = None
    """
    Overall enrollment state
    """

    cycle_status: typing_extensions.Annotated[
        typing.Optional[EnrollmentResponseDataCycleStatus],
        FieldMetadata(alias="cycleStatus"),
        pydantic.Field(alias="cycleStatus", description="Current cycle state"),
    ] = None
    """
    Current cycle state
    """

    week_status: typing_extensions.Annotated[
        typing.Optional[EnrollmentResponseDataWeekStatus],
        FieldMetadata(alias="weekStatus"),
        pydantic.Field(alias="weekStatus", description="Current week state"),
    ] = None
    """
    Current week state
    """

    current_workout_session: typing_extensions.Annotated[
        typing.Optional[EnrollmentResponseDataCurrentWorkoutSession],
        FieldMetadata(alias="currentWorkoutSession"),
        pydantic.Field(alias="currentWorkoutSession", description="Current in-progress workout session if any"),
    ] = None
    """
    Current in-progress workout session if any
    """

    enrolled_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="enrolledAt"), pydantic.Field(alias="enrolledAt")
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
