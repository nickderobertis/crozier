

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScheduleFilterParameters(UniversalBaseModel):
    count: typing.Optional[int] = None
    earliest_start: typing_extensions.Annotated[
        typing.Optional[dt.date], FieldMetadata(alias="earliestStart"), pydantic.Field(alias="earliestStart")
    ] = None
    earliest_start_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="earliestStartTime"), pydantic.Field(alias="earliestStartTime")
    ] = None
    until: typing.Optional[dt.date] = None
    include_dates: typing_extensions.Annotated[
        typing.Optional[typing.List[dt.date]], FieldMetadata(alias="includeDates"), pydantic.Field(alias="includeDates")
    ] = None
    exclude_dates: typing_extensions.Annotated[
        typing.Optional[typing.List[dt.date]], FieldMetadata(alias="excludeDates"), pydantic.Field(alias="excludeDates")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
