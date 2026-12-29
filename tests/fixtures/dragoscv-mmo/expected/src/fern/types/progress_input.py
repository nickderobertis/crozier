

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_kind import MediaKind


class ProgressInput(UniversalBaseModel):
    profile_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profileId"),
        pydantic.Field(alias="profileId", description="Required unless ?profile= is given."),
    ] = None
    """
    Required unless ?profile= is given.
    """

    kind: MediaKind
    tmdb_id: typing_extensions.Annotated[int, FieldMetadata(alias="tmdbId"), pydantic.Field(alias="tmdbId")]
    season: typing.Optional[int] = None
    episode: typing.Optional[int] = None
    position_sec: typing_extensions.Annotated[
        float, FieldMetadata(alias="positionSec"), pydantic.Field(alias="positionSec")
    ]
    duration_sec: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="durationSec"), pydantic.Field(alias="durationSec")
    ] = None
    completed: typing.Optional[bool] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="Epoch ms; defaults to server time."),
    ] = None
    """
    Epoch ms; defaults to server time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
