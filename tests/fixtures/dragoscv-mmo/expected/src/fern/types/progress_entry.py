

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_kind import MediaKind


class ProgressEntry(UniversalBaseModel):
    profile_id: typing_extensions.Annotated[str, FieldMetadata(alias="profileId"), pydantic.Field(alias="profileId")]
    kind: MediaKind
    tmdb_id: typing_extensions.Annotated[int, FieldMetadata(alias="tmdbId"), pydantic.Field(alias="tmdbId")]
    season: int
    episode: int
    position_sec: typing_extensions.Annotated[
        float, FieldMetadata(alias="positionSec"), pydantic.Field(alias="positionSec")
    ]
    duration_sec: typing_extensions.Annotated[
        float, FieldMetadata(alias="durationSec"), pydantic.Field(alias="durationSec")
    ]
    completed: bool
    updated_at: typing_extensions.Annotated[int, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]
    rev: typing.Optional[int] = pydantic.Field(default=None)
    """
    Revision at which this row was last written.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
