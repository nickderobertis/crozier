

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AniListTag(UniversalBaseModel):
    category: typing_extensions.Annotated[str, FieldMetadata(alias="Category"), pydantic.Field(alias="Category")]
    is_adult: typing_extensions.Annotated[bool, FieldMetadata(alias="IsAdult"), pydantic.Field(alias="IsAdult")]
    is_general_spoiler: typing_extensions.Annotated[
        bool, FieldMetadata(alias="IsGeneralSpoiler"), pydantic.Field(alias="IsGeneralSpoiler")
    ]
    is_media_spoiler: typing_extensions.Annotated[
        bool, FieldMetadata(alias="IsMediaSpoiler"), pydantic.Field(alias="IsMediaSpoiler")
    ]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    rank: typing_extensions.Annotated[int, FieldMetadata(alias="Rank"), pydantic.Field(alias="Rank")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
