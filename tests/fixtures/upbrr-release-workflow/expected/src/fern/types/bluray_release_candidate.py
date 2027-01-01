

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bluray_image import BlurayImage
from .bluray_specs import BluraySpecs


class BlurayReleaseCandidate(UniversalBaseModel):
    accepted: typing_extensions.Annotated[bool, FieldMetadata(alias="Accepted"), pydantic.Field(alias="Accepted")]
    country: typing_extensions.Annotated[str, FieldMetadata(alias="Country"), pydantic.Field(alias="Country")]
    cover_images: typing_extensions.Annotated[
        typing.List[BlurayImage], FieldMetadata(alias="CoverImages"), pydantic.Field(alias="CoverImages")
    ]
    generic_disc: typing_extensions.Annotated[
        bool, FieldMetadata(alias="GenericDisc"), pydantic.Field(alias="GenericDisc")
    ]
    match_notes: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="MatchNotes"), pydantic.Field(alias="MatchNotes")
    ]
    movie_title: typing_extensions.Annotated[str, FieldMetadata(alias="MovieTitle"), pydantic.Field(alias="MovieTitle")]
    movie_year: typing_extensions.Annotated[str, FieldMetadata(alias="MovieYear"), pydantic.Field(alias="MovieYear")]
    price: typing_extensions.Annotated[str, FieldMetadata(alias="Price"), pydantic.Field(alias="Price")]
    product_id: typing_extensions.Annotated[str, FieldMetadata(alias="ProductID"), pydantic.Field(alias="ProductID")]
    publisher: typing_extensions.Annotated[str, FieldMetadata(alias="Publisher"), pydantic.Field(alias="Publisher")]
    region: typing_extensions.Annotated[str, FieldMetadata(alias="Region"), pydantic.Field(alias="Region")]
    release_id: typing_extensions.Annotated[str, FieldMetadata(alias="ReleaseID"), pydantic.Field(alias="ReleaseID")]
    score: typing_extensions.Annotated[float, FieldMetadata(alias="Score"), pydantic.Field(alias="Score")]
    specs: typing_extensions.Annotated[BluraySpecs, FieldMetadata(alias="Specs"), pydantic.Field(alias="Specs")]
    specs_missing: typing_extensions.Annotated[
        bool, FieldMetadata(alias="SpecsMissing"), pydantic.Field(alias="SpecsMissing")
    ]
    title: typing_extensions.Annotated[str, FieldMetadata(alias="Title"), pydantic.Field(alias="Title")]
    url: typing_extensions.Annotated[str, FieldMetadata(alias="URL"), pydantic.Field(alias="URL")]
    warnings: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Warnings"), pydantic.Field(alias="Warnings")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
