

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .track_language_correction import TrackLanguageCorrection


class MetadataOverrides(UniversalBaseModel):
    alternate_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="AlternateTitle"), pydantic.Field(alias="AlternateTitle")
    ] = None
    anime: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Anime"), pydantic.Field(alias="Anime")
    ] = None
    audio_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="AudioLanguages"), pydantic.Field(alias="AudioLanguages")
    ] = None
    commentary: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Commentary"), pydantic.Field(alias="Commentary")
    ] = None
    distributor: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Distributor"), pydantic.Field(alias="Distributor")
    ] = None
    genres: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="Genres"), pydantic.Field(alias="Genres")
    ] = None
    hardcoded_subs: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="HardcodedSubs"), pydantic.Field(alias="HardcodedSubs")
    ] = None
    hardcoded_subtitle_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="HardcodedSubtitleLanguages"),
        pydantic.Field(alias="HardcodedSubtitleLanguages"),
    ] = None
    original_language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="OriginalLanguage"), pydantic.Field(alias="OriginalLanguage")
    ] = None
    original_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="OriginalTitle"), pydantic.Field(alias="OriginalTitle")
    ] = None
    personal_release: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="PersonalRelease"), pydantic.Field(alias="PersonalRelease")
    ] = None
    stream_optimized: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="StreamOptimized"), pydantic.Field(alias="StreamOptimized")
    ] = None
    subtitle_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="SubtitleLanguages"),
        pydantic.Field(alias="SubtitleLanguages"),
    ] = None
    title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Title"), pydantic.Field(alias="Title")
    ] = None
    track_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackLanguageCorrection]],
        FieldMetadata(alias="TrackLanguages"),
        pydantic.Field(alias="TrackLanguages"),
    ] = None
    web_dv: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="WebDV"), pydantic.Field(alias="WebDV")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
