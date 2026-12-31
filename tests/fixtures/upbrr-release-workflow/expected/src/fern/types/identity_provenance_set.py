

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .identity_provenance import IdentityProvenance


class IdentityProvenanceSet(UniversalBaseModel):
    category: typing_extensions.Annotated[
        IdentityProvenance, FieldMetadata(alias="Category"), pydantic.Field(alias="Category")
    ]
    imdb: typing_extensions.Annotated[IdentityProvenance, FieldMetadata(alias="IMDB"), pydantic.Field(alias="IMDB")]
    mal: typing_extensions.Annotated[IdentityProvenance, FieldMetadata(alias="MAL"), pydantic.Field(alias="MAL")]
    tmdb: typing_extensions.Annotated[IdentityProvenance, FieldMetadata(alias="TMDB"), pydantic.Field(alias="TMDB")]
    tvdb: typing_extensions.Annotated[IdentityProvenance, FieldMetadata(alias="TVDB"), pydantic.Field(alias="TVDB")]
    t_vmaze: typing_extensions.Annotated[
        IdentityProvenance, FieldMetadata(alias="TVmaze"), pydantic.Field(alias="TVmaze")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
