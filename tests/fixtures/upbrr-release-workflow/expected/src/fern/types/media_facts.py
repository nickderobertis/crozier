

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fact_provenance import FactProvenance
from .hdr_facts import HdrFacts
from .media_track_facts import MediaTrackFacts


class MediaFacts(UniversalBaseModel):
    anime: typing_extensions.Annotated[bool, FieldMetadata(alias="Anime"), pydantic.Field(alias="Anime")]
    audio: typing_extensions.Annotated[str, FieldMetadata(alias="Audio"), pydantic.Field(alias="Audio")]
    audio_languages: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="AudioLanguages"), pydantic.Field(alias="AudioLanguages")
    ]
    audio_languages_provenance: typing_extensions.Annotated[
        FactProvenance,
        FieldMetadata(alias="AudioLanguagesProvenance"),
        pydantic.Field(alias="AudioLanguagesProvenance"),
    ]
    bit_depth: typing_extensions.Annotated[str, FieldMetadata(alias="BitDepth"), pydantic.Field(alias="BitDepth")]
    channels: typing_extensions.Annotated[str, FieldMetadata(alias="Channels"), pydantic.Field(alias="Channels")]
    commentary: typing_extensions.Annotated[bool, FieldMetadata(alias="Commentary"), pydantic.Field(alias="Commentary")]
    container: typing_extensions.Annotated[str, FieldMetadata(alias="Container"), pydantic.Field(alias="Container")]
    distributor: typing_extensions.Annotated[
        str, FieldMetadata(alias="Distributor"), pydantic.Field(alias="Distributor")
    ]
    distributor_provenance: typing_extensions.Annotated[
        FactProvenance, FieldMetadata(alias="DistributorProvenance"), pydantic.Field(alias="DistributorProvenance")
    ]
    edition: typing_extensions.Annotated[str, FieldMetadata(alias="Edition"), pydantic.Field(alias="Edition")]
    hdr: typing_extensions.Annotated[str, FieldMetadata(alias="HDR"), pydantic.Field(alias="HDR")]
    hdr_facts: typing_extensions.Annotated[HdrFacts, FieldMetadata(alias="HDRFacts"), pydantic.Field(alias="HDRFacts")]
    hardcoded_subs: typing_extensions.Annotated[
        bool, FieldMetadata(alias="HardcodedSubs"), pydantic.Field(alias="HardcodedSubs")
    ]
    hardcoded_subs_provenance: typing_extensions.Annotated[
        FactProvenance, FieldMetadata(alias="HardcodedSubsProvenance"), pydantic.Field(alias="HardcodedSubsProvenance")
    ]
    hardcoded_subtitle_languages: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="HardcodedSubtitleLanguages"),
        pydantic.Field(alias="HardcodedSubtitleLanguages"),
    ]
    hardcoded_subtitle_languages_provenance: typing_extensions.Annotated[
        FactProvenance,
        FieldMetadata(alias="HardcodedSubtitleLanguagesProvenance"),
        pydantic.Field(alias="HardcodedSubtitleLanguagesProvenance"),
    ]
    has_encode_settings: typing_extensions.Annotated[
        bool, FieldMetadata(alias="HasEncodeSettings"), pydantic.Field(alias="HasEncodeSettings")
    ]
    media_info_unique_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="MediaInfoUniqueID"), pydantic.Field(alias="MediaInfoUniqueID")
    ]
    original_language: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalLanguage"), pydantic.Field(alias="OriginalLanguage")
    ]
    original_language_provenance: typing_extensions.Annotated[
        FactProvenance,
        FieldMetadata(alias="OriginalLanguageProvenance"),
        pydantic.Field(alias="OriginalLanguageProvenance"),
    ]
    region: typing_extensions.Annotated[str, FieldMetadata(alias="Region"), pydantic.Field(alias="Region")]
    repack: typing_extensions.Annotated[str, FieldMetadata(alias="Repack"), pydantic.Field(alias="Repack")]
    service: typing_extensions.Annotated[str, FieldMetadata(alias="Service"), pydantic.Field(alias="Service")]
    service_long_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="ServiceLongName"), pydantic.Field(alias="ServiceLongName")
    ]
    source: typing_extensions.Annotated[str, FieldMetadata(alias="Source"), pydantic.Field(alias="Source")]
    stream_optimized: typing_extensions.Annotated[
        int, FieldMetadata(alias="StreamOptimized"), pydantic.Field(alias="StreamOptimized")
    ]
    subtitle_languages: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="SubtitleLanguages"), pydantic.Field(alias="SubtitleLanguages")
    ]
    subtitle_languages_provenance: typing_extensions.Annotated[
        FactProvenance,
        FieldMetadata(alias="SubtitleLanguagesProvenance"),
        pydantic.Field(alias="SubtitleLanguagesProvenance"),
    ]
    three_d: typing_extensions.Annotated[str, FieldMetadata(alias="ThreeD"), pydantic.Field(alias="ThreeD")]
    track_audio_languages: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="TrackAudioLanguages"), pydantic.Field(alias="TrackAudioLanguages")
    ]
    track_coverage_complete: typing_extensions.Annotated[
        bool, FieldMetadata(alias="TrackCoverageComplete"), pydantic.Field(alias="TrackCoverageComplete")
    ]
    track_subtitle_languages: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="TrackSubtitleLanguages"), pydantic.Field(alias="TrackSubtitleLanguages")
    ]
    tracks: typing_extensions.Annotated[
        typing.List[MediaTrackFacts], FieldMetadata(alias="Tracks"), pydantic.Field(alias="Tracks")
    ]
    type: typing_extensions.Annotated[str, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")]
    uhd: typing_extensions.Annotated[str, FieldMetadata(alias="UHD"), pydantic.Field(alias="UHD")]
    video_codec: typing_extensions.Annotated[str, FieldMetadata(alias="VideoCodec"), pydantic.Field(alias="VideoCodec")]
    video_encode: typing_extensions.Annotated[
        str, FieldMetadata(alias="VideoEncode"), pydantic.Field(alias="VideoEncode")
    ]
    web_dv: typing_extensions.Annotated[bool, FieldMetadata(alias="WebDV"), pydantic.Field(alias="WebDV")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
