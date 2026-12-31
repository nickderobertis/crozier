

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ThrottleLimitEvent(UniversalBaseModel):
    timestamp: dt.date
    limit: int
    time_left_in_seconds: typing_extensions.Annotated[
        int, FieldMetadata(alias="timeLeftInSeconds"), pydantic.Field(alias="timeLeftInSeconds")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
