

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workout_exercises_item import WorkoutExercisesItem


class Workout(UniversalBaseModel):
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    program_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="programId"), pydantic.Field(alias="programId")
    ] = None
    cycle_iteration: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="cycleIteration"), pydantic.Field(alias="cycleIteration")
    ] = None
    week_number: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="weekNumber"), pydantic.Field(alias="weekNumber")
    ] = None
    day_slug: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="daySlug"), pydantic.Field(alias="daySlug")
    ] = None
    date: typing.Optional[dt.date] = None
    exercises: typing.Optional[typing.List[WorkoutExercisesItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
