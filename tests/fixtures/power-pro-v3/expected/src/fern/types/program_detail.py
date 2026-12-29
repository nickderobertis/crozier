

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .program_detail_cycle import ProgramDetailCycle
from .program_detail_daily_lookup import ProgramDetailDailyLookup
from .program_detail_weekly_lookup import ProgramDetailWeeklyLookup


class ProgramDetail(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    slug: typing.Optional[str] = None
    description: typing.Optional[str] = None
    cycle: typing.Optional[ProgramDetailCycle] = None
    weekly_lookup: typing_extensions.Annotated[
        typing.Optional[ProgramDetailWeeklyLookup],
        FieldMetadata(alias="weeklyLookup"),
        pydantic.Field(alias="weeklyLookup"),
    ] = None
    daily_lookup: typing_extensions.Annotated[
        typing.Optional[ProgramDetailDailyLookup],
        FieldMetadata(alias="dailyLookup"),
        pydantic.Field(alias="dailyLookup"),
    ] = None
    default_rounding: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="defaultRounding"), pydantic.Field(alias="defaultRounding")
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
