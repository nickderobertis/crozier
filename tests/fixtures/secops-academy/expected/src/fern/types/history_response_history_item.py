

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HistoryResponseHistoryItem(UniversalBaseModel):
    attempt_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="attemptId"), pydantic.Field(alias="attemptId")
    ] = None
    lab_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="labId"), pydantic.Field(alias="labId")
    ] = None
    lab_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="labTitle"), pydantic.Field(alias="labTitle")
    ] = None
    activity_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="activityId"), pydantic.Field(alias="activityId")
    ] = None
    answer: typing.Optional[str] = None
    correct: typing.Optional[bool] = None
    points_earned: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pointsEarned"), pydantic.Field(alias="pointsEarned")
    ] = None
    answered_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="answeredAt"), pydantic.Field(alias="answeredAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
