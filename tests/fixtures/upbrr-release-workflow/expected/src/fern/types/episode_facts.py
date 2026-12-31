

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EpisodeFacts(UniversalBaseModel):
    air_days: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="AirDays"), pydantic.Field(alias="AirDays")
    ]
    air_time: typing_extensions.Annotated[str, FieldMetadata(alias="AirTime"), pydantic.Field(alias="AirTime")]
    air_timezone: typing_extensions.Annotated[
        str, FieldMetadata(alias="AirTimezone"), pydantic.Field(alias="AirTimezone")
    ]
    air_timezone_source: typing_extensions.Annotated[
        str, FieldMetadata(alias="AirTimezoneSource"), pydantic.Field(alias="AirTimezoneSource")
    ]
    aired_date: typing_extensions.Annotated[str, FieldMetadata(alias="AiredDate"), pydantic.Field(alias="AiredDate")]
    daily_date: typing_extensions.Annotated[str, FieldMetadata(alias="DailyDate"), pydantic.Field(alias="DailyDate")]
    date_matched: typing_extensions.Annotated[
        bool, FieldMetadata(alias="DateMatched"), pydantic.Field(alias="DateMatched")
    ]
    episode: typing_extensions.Annotated[int, FieldMetadata(alias="Episode"), pydantic.Field(alias="Episode")]
    episode_label: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeLabel"), pydantic.Field(alias="EpisodeLabel")
    ]
    overview: typing_extensions.Annotated[str, FieldMetadata(alias="Overview"), pydantic.Field(alias="Overview")]
    pack: typing_extensions.Annotated[bool, FieldMetadata(alias="Pack"), pydantic.Field(alias="Pack")]
    season: typing_extensions.Annotated[int, FieldMetadata(alias="Season"), pydantic.Field(alias="Season")]
    season_label: typing_extensions.Annotated[
        str, FieldMetadata(alias="SeasonLabel"), pydantic.Field(alias="SeasonLabel")
    ]
    title: typing_extensions.Annotated[str, FieldMetadata(alias="Title"), pydantic.Field(alias="Title")]
    year: typing_extensions.Annotated[int, FieldMetadata(alias="Year"), pydantic.Field(alias="Year")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
