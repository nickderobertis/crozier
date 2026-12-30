

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Track(UniversalBaseModel):
    """
    Row of the companion tracks table. Every field except id, userId, filepath and filename is nullable.
    """

    id: typing.Optional[int] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    filepath: typing.Optional[str] = None
    filename: typing.Optional[str] = None
    artist: typing.Optional[str] = None
    title: typing.Optional[str] = None
    album: typing.Optional[str] = None
    remix: typing.Optional[str] = None
    label: typing.Optional[str] = None
    bpm: typing.Optional[float] = None
    key_camelot: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keyCamelot"), pydantic.Field(alias="keyCamelot")
    ] = None
    key_musical: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keyMusical"), pydantic.Field(alias="keyMusical")
    ] = None
    duration: typing.Optional[int] = None
    energy: typing.Optional[int] = None
    genre: typing.Optional[str] = None
    subgenre: typing.Optional[str] = None
    mood: typing.Optional[str] = None
    color: typing.Optional[str] = None
    vocal_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="vocalType"), pydantic.Field(alias="vocalType")
    ] = None
    set_position: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="setPosition"), pydantic.Field(alias="setPosition")
    ] = None
    mixability: typing.Optional[int] = None
    is_processed: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isProcessed"), pydantic.Field(alias="isProcessed")
    ] = None
    file_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fileSize"), pydantic.Field(alias="fileSize")
    ] = None
    format: typing.Optional[str] = None
    bitrate: typing.Optional[int] = None
    sample_rate: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sampleRate"), pydantic.Field(alias="sampleRate")
    ] = None
    added_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="addedAt"), pydantic.Field(alias="addedAt")
    ] = None
    analyzed_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="analyzedAt"), pydantic.Field(alias="analyzedAt")
    ] = None
    rating: typing.Optional[int] = None
    is_favorite: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isFavorite"), pydantic.Field(alias="isFavorite")
    ] = None
    tags: typing.Optional[str] = pydantic.Field(default=None)
    """
    JSON-encoded string array.
    """

    artwork_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="artworkUrl"), pydantic.Field(alias="artworkUrl")
    ] = None
    musicbrainz_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="musicbrainzId"), pydantic.Field(alias="musicbrainzId")
    ] = None
    release_mbid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseMbid"), pydantic.Field(alias="releaseMbid")
    ] = None
    isrc: typing.Optional[str] = None
    year: typing.Optional[int] = None
    comment: typing.Optional[str] = None
    lyrics: typing.Optional[str] = None
    synced_lyrics: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="syncedLyrics"), pydantic.Field(alias="syncedLyrics")
    ] = None
    is_hidden: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isHidden"), pydantic.Field(alias="isHidden")
    ] = None
    source_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceUrl"), pydantic.Field(alias="sourceUrl")
    ] = None
    source_platform: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourcePlatform"), pydantic.Field(alias="sourcePlatform")
    ] = None
    source_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")
    ] = None
    related_track_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="relatedTrackId"), pydantic.Field(alias="relatedTrackId")
    ] = None
    device_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deviceId"), pydantic.Field(alias="deviceId")
    ] = None
    is_offline_available: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isOfflineAvailable"), pydantic.Field(alias="isOfflineAvailable")
    ] = None
    stems_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stemsStatus"), pydantic.Field(alias="stemsStatus")
    ] = None
    stems_vocals_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stemsVocalsPath"), pydantic.Field(alias="stemsVocalsPath")
    ] = None
    stems_drums_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stemsDrumsPath"), pydantic.Field(alias="stemsDrumsPath")
    ] = None
    stems_bass_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stemsBassPath"), pydantic.Field(alias="stemsBassPath")
    ] = None
    stems_melody_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stemsMelodyPath"), pydantic.Field(alias="stemsMelodyPath")
    ] = None
    stems_analyzed_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stemsAnalyzedAt"), pydantic.Field(alias="stemsAnalyzedAt")
    ] = None
    stems_model: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stemsModel"), pydantic.Field(alias="stemsModel")
    ] = None
    stems_error: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stemsError"), pydantic.Field(alias="stemsError")
    ] = None
    loudness_lufs: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="loudnessLufs"), pydantic.Field(alias="loudnessLufs")
    ] = None
    loudness_true_peak_dbfs: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="loudnessTruePeakDbfs"),
        pydantic.Field(alias="loudnessTruePeakDbfs"),
    ] = None
    loudness_range_lu: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="loudnessRangeLu"), pydantic.Field(alias="loudnessRangeLu")
    ] = None
    acoustid_fingerprint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="acoustidFingerprint"), pydantic.Field(alias="acoustidFingerprint")
    ] = None
    acoustid_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="acoustidId"), pydantic.Field(alias="acoustidId")
    ] = None
    bpm_confidence: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="bpmConfidence"), pydantic.Field(alias="bpmConfidence")
    ] = None
    key_confidence: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="keyConfidence"), pydantic.Field(alias="keyConfidence")
    ] = None
    beats: typing.Optional[str] = pydantic.Field(default=None)
    """
    JSON-encoded number array.
    """

    downbeats: typing.Optional[str] = pydantic.Field(default=None)
    """
    JSON-encoded number array.
    """

    chord_progression: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="chordProgression"),
        pydantic.Field(alias="chordProgression", description="JSON-encoded array."),
    ] = None
    """
    JSON-encoded array.
    """

    structure_segments: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="structureSegments"),
        pydantic.Field(alias="structureSegments", description="JSON-encoded array."),
    ] = None
    """
    JSON-encoded array.
    """

    dsp_analyzed_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dspAnalyzedAt"), pydantic.Field(alias="dspAnalyzedAt")
    ] = None
    sha256: typing.Optional[str] = None
    field_versions: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fieldVersions"),
        pydantic.Field(alias="fieldVersions", description="JSON-encoded map of column to ISO-8601 timestamp."),
    ] = None
    """
    JSON-encoded map of column to ISO-8601 timestamp.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
