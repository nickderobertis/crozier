

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AniListAiringEpisode(UniversalBaseModel):
    airing_at: typing_extensions.Annotated[int, FieldMetadata(alias="AiringAt"), pydantic.Field(alias="AiringAt")]
    episode: typing_extensions.Annotated[int, FieldMetadata(alias="Episode"), pydantic.Field(alias="Episode")]
    time_until_airing: typing_extensions.Annotated[
        int, FieldMetadata(alias="TimeUntilAiring"), pydantic.Field(alias="TimeUntilAiring")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
