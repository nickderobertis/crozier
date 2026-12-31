

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .override_state import OverrideState


class IdentityOverrideState(UniversalBaseModel):
    category: typing_extensions.Annotated[
        OverrideState, FieldMetadata(alias="Category"), pydantic.Field(alias="Category")
    ]
    imdb: typing_extensions.Annotated[OverrideState, FieldMetadata(alias="IMDB"), pydantic.Field(alias="IMDB")]
    mal: typing_extensions.Annotated[OverrideState, FieldMetadata(alias="MAL"), pydantic.Field(alias="MAL")]
    tmdb: typing_extensions.Annotated[OverrideState, FieldMetadata(alias="TMDB"), pydantic.Field(alias="TMDB")]
    tvdb: typing_extensions.Annotated[OverrideState, FieldMetadata(alias="TVDB"), pydantic.Field(alias="TVDB")]
    t_vmaze: typing_extensions.Annotated[OverrideState, FieldMetadata(alias="TVmaze"), pydantic.Field(alias="TVmaze")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
