

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .canonical_category import CanonicalCategory
from .identity_provider import IdentityProvider


class ExternalIdentityCandidate(UniversalBaseModel):
    category: typing_extensions.Annotated[
        CanonicalCategory, FieldMetadata(alias="Category"), pydantic.Field(alias="Category")
    ]
    id: typing_extensions.Annotated[int, FieldMetadata(alias="ID"), pydantic.Field(alias="ID")]
    media_type: typing_extensions.Annotated[str, FieldMetadata(alias="MediaType"), pydantic.Field(alias="MediaType")]
    original_title: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalTitle"), pydantic.Field(alias="OriginalTitle")
    ]
    overview: typing_extensions.Annotated[str, FieldMetadata(alias="Overview"), pydantic.Field(alias="Overview")]
    poster_url: typing_extensions.Annotated[str, FieldMetadata(alias="PosterURL"), pydantic.Field(alias="PosterURL")]
    provider: typing_extensions.Annotated[
        IdentityProvider, FieldMetadata(alias="Provider"), pydantic.Field(alias="Provider")
    ]
    similarity: typing_extensions.Annotated[
        float, FieldMetadata(alias="Similarity"), pydantic.Field(alias="Similarity")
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
