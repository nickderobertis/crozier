

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LibraryStatsHealth(UniversalBaseModel):
    total: int
    missing_genre: typing_extensions.Annotated[
        int, FieldMetadata(alias="missingGenre"), pydantic.Field(alias="missingGenre")
    ]
    missing_bpm: typing_extensions.Annotated[int, FieldMetadata(alias="missingBpm"), pydantic.Field(alias="missingBpm")]
    missing_key: typing_extensions.Annotated[int, FieldMetadata(alias="missingKey"), pydantic.Field(alias="missingKey")]
    missing_energy: typing_extensions.Annotated[
        int, FieldMetadata(alias="missingEnergy"), pydantic.Field(alias="missingEnergy")
    ]
    missing_artwork: typing_extensions.Annotated[
        int, FieldMetadata(alias="missingArtwork"), pydantic.Field(alias="missingArtwork")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
