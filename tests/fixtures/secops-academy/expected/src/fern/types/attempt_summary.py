

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AttemptSummary(UniversalBaseModel):
    id: typing.Optional[str] = None
    lab_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="labId"), pydantic.Field(alias="labId")
    ] = None
    activity_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="activityId"), pydantic.Field(alias="activityId")
    ] = None
    correct: typing.Optional[bool] = None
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
