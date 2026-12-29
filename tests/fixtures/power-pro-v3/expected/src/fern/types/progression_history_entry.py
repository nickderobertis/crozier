

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProgressionHistoryEntry(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    lift_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="liftId"), pydantic.Field(alias="liftId")
    ] = None
    progression_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="progressionId"), pydantic.Field(alias="progressionId")
    ] = None
    previous_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="previousValue"), pydantic.Field(alias="previousValue")
    ] = None
    new_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="newValue"), pydantic.Field(alias="newValue")
    ] = None
    delta: typing.Optional[float] = None
    applied_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="appliedAt"), pydantic.Field(alias="appliedAt")
    ] = None
    triggered_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="triggeredBy"), pydantic.Field(alias="triggeredBy")
    ] = None
    cycle_iteration: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="cycleIteration"), pydantic.Field(alias="cycleIteration")
    ] = None
    week_number: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="weekNumber"), pydantic.Field(alias="weekNumber")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
