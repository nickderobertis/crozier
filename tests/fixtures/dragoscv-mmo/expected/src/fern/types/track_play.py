

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrackPlay(UniversalBaseModel):
    id: int
    profile_id: typing_extensions.Annotated[str, FieldMetadata(alias="profileId"), pydantic.Field(alias="profileId")]
    track_key: typing_extensions.Annotated[str, FieldMetadata(alias="trackKey"), pydantic.Field(alias="trackKey")]
    played_at: typing_extensions.Annotated[int, FieldMetadata(alias="playedAt"), pydantic.Field(alias="playedAt")]
    duration_sec: typing_extensions.Annotated[
        float, FieldMetadata(alias="durationSec"), pydantic.Field(alias="durationSec")
    ]
    completed: bool
    rev: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
