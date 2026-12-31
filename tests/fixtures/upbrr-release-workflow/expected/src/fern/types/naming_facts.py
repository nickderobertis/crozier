

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fact_provenance import FactProvenance
from .generated_release_name_variants import GeneratedReleaseNameVariants
from .release_name_document import ReleaseNameDocument
from .release_name_presentation import ReleaseNamePresentation


class NamingFacts(UniversalBaseModel):
    alternate_title: typing_extensions.Annotated[
        str, FieldMetadata(alias="AlternateTitle"), pydantic.Field(alias="AlternateTitle")
    ]
    alternate_title_provenance: typing_extensions.Annotated[
        FactProvenance,
        FieldMetadata(alias="AlternateTitleProvenance"),
        pydantic.Field(alias="AlternateTitleProvenance"),
    ]
    artist: typing_extensions.Annotated[str, FieldMetadata(alias="Artist"), pydantic.Field(alias="Artist")]
    audio: typing_extensions.Annotated[typing.List[str], FieldMetadata(alias="Audio"), pydantic.Field(alias="Audio")]
    channels: typing_extensions.Annotated[str, FieldMetadata(alias="Channels"), pydantic.Field(alias="Channels")]
    clean_name: typing_extensions.Annotated[str, FieldMetadata(alias="CleanName"), pydantic.Field(alias="CleanName")]
    codecs: typing_extensions.Annotated[typing.List[str], FieldMetadata(alias="Codecs"), pydantic.Field(alias="Codecs")]
    collection: typing_extensions.Annotated[str, FieldMetadata(alias="Collection"), pydantic.Field(alias="Collection")]
    day: typing_extensions.Annotated[int, FieldMetadata(alias="Day"), pydantic.Field(alias="Day")]
    disc: typing_extensions.Annotated[str, FieldMetadata(alias="Disc"), pydantic.Field(alias="Disc")]
    editions: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Editions"), pydantic.Field(alias="Editions")
    ]
    extension: typing_extensions.Annotated[str, FieldMetadata(alias="Extension"), pydantic.Field(alias="Extension")]
    filename: typing_extensions.Annotated[str, FieldMetadata(alias="Filename"), pydantic.Field(alias="Filename")]
    generated_name: typing_extensions.Annotated[
        typing.Optional[ReleaseNameDocument],
        FieldMetadata(alias="GeneratedName"),
        pydantic.Field(alias="GeneratedName"),
    ] = None
    generated_release_names: typing_extensions.Annotated[
        GeneratedReleaseNameVariants,
        FieldMetadata(alias="GeneratedReleaseNames"),
        pydantic.Field(alias="GeneratedReleaseNames"),
    ]
    genre: typing_extensions.Annotated[str, FieldMetadata(alias="Genre"), pydantic.Field(alias="Genre")]
    genres: typing_extensions.Annotated[typing.List[str], FieldMetadata(alias="Genres"), pydantic.Field(alias="Genres")]
    genres_provenance: typing_extensions.Annotated[
        FactProvenance, FieldMetadata(alias="GenresProvenance"), pydantic.Field(alias="GenresProvenance")
    ]
    group: typing_extensions.Annotated[str, FieldMetadata(alias="Group"), pydantic.Field(alias="Group")]
    hdr: typing_extensions.Annotated[typing.List[str], FieldMetadata(alias="HDR"), pydantic.Field(alias="HDR")]
    languages: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Languages"), pydantic.Field(alias="Languages")
    ]
    month: typing_extensions.Annotated[int, FieldMetadata(alias="Month"), pydantic.Field(alias="Month")]
    name_presentation: typing_extensions.Annotated[
        ReleaseNamePresentation, FieldMetadata(alias="NamePresentation"), pydantic.Field(alias="NamePresentation")
    ]
    name_without_tag: typing_extensions.Annotated[
        str, FieldMetadata(alias="NameWithoutTag"), pydantic.Field(alias="NameWithoutTag")
    ]
    original_title: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalTitle"), pydantic.Field(alias="OriginalTitle")
    ]
    original_title_provenance: typing_extensions.Annotated[
        FactProvenance, FieldMetadata(alias="OriginalTitleProvenance"), pydantic.Field(alias="OriginalTitleProvenance")
    ]
    other: typing_extensions.Annotated[typing.List[str], FieldMetadata(alias="Other"), pydantic.Field(alias="Other")]
    personal: typing_extensions.Annotated[bool, FieldMetadata(alias="Personal"), pydantic.Field(alias="Personal")]
    region: typing_extensions.Annotated[str, FieldMetadata(alias="Region"), pydantic.Field(alias="Region")]
    release_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="ReleaseName"), pydantic.Field(alias="ReleaseName")
    ]
    resolution: typing_extensions.Annotated[str, FieldMetadata(alias="Resolution"), pydantic.Field(alias="Resolution")]
    scene: typing_extensions.Annotated[bool, FieldMetadata(alias="Scene"), pydantic.Field(alias="Scene")]
    scene_name: typing_extensions.Annotated[str, FieldMetadata(alias="SceneName"), pydantic.Field(alias="SceneName")]
    site: typing_extensions.Annotated[str, FieldMetadata(alias="Site"), pydantic.Field(alias="Site")]
    size: typing_extensions.Annotated[str, FieldMetadata(alias="Size"), pydantic.Field(alias="Size")]
    source: typing_extensions.Annotated[str, FieldMetadata(alias="Source"), pydantic.Field(alias="Source")]
    subtitle: typing_extensions.Annotated[str, FieldMetadata(alias="Subtitle"), pydantic.Field(alias="Subtitle")]
    tag: typing_extensions.Annotated[str, FieldMetadata(alias="Tag"), pydantic.Field(alias="Tag")]
    title: typing_extensions.Annotated[str, FieldMetadata(alias="Title"), pydantic.Field(alias="Title")]
    title_provenance: typing_extensions.Annotated[
        FactProvenance, FieldMetadata(alias="TitleProvenance"), pydantic.Field(alias="TitleProvenance")
    ]
    type: typing_extensions.Annotated[str, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")]
    version: typing_extensions.Annotated[str, FieldMetadata(alias="Version"), pydantic.Field(alias="Version")]
    year: typing_extensions.Annotated[int, FieldMetadata(alias="Year"), pydantic.Field(alias="Year")]
    year_provenance: typing_extensions.Annotated[
        FactProvenance, FieldMetadata(alias="YearProvenance"), pydantic.Field(alias="YearProvenance")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
