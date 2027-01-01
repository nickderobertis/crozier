

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseNamePresentation(UniversalBaseModel):
    omit_alternate_title: typing_extensions.Annotated[
        bool, FieldMetadata(alias="OmitAlternateTitle"), pydantic.Field(alias="OmitAlternateTitle")
    ]
    omit_season_episode: typing_extensions.Annotated[
        bool, FieldMetadata(alias="OmitSeasonEpisode"), pydantic.Field(alias="OmitSeasonEpisode")
    ]
    omit_year: typing_extensions.Annotated[bool, FieldMetadata(alias="OmitYear"), pydantic.Field(alias="OmitYear")]
    use_daily_date: typing_extensions.Annotated[
        bool, FieldMetadata(alias="UseDailyDate"), pydantic.Field(alias="UseDailyDate")
    ]
    version: typing_extensions.Annotated[str, FieldMetadata(alias="Version"), pydantic.Field(alias="Version")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
