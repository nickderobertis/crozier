

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingSpeechSpeechPropertiesProto(UniversalBaseModel):
    """
    The information about spoken content that's based on purely the media resource contents (and not the embedding page or context, etc).
    """

    audio_duration: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="audioDuration"),
        pydantic.Field(
            alias="audioDuration",
            description="Duration of audio in processed fragment (including non-speech), in seconds.",
        ),
    ] = None
    """
    Duration of audio in processed fragment (including non-speech), in seconds.
    """

    audio_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="audioOnly"),
        pydantic.Field(
            alias="audioOnly", description="If true, the media file is audio-only. If false, also has video track(s)."
        ),
    ] = None
    """
    If true, the media file is audio-only. If false, also has video track(s).
    """

    estimated_audio_duration: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="estimatedAudioDuration"),
        pydantic.Field(
            alias="estimatedAudioDuration",
            description="Estimated duration of audio in the whole file (including non-speech), in seconds. If this is greater than 0, then it will either be equal to audio_duration (when truncated_file is false), or to the length of the content (audio or video) according to the file header (when truncated_file is true).",
        ),
    ] = None
    """
    Estimated duration of audio in the whole file (including non-speech), in seconds. If this is greater than 0, then it will either be equal to audio_duration (when truncated_file is false), or to the length of the content (audio or video) according to the file header (when truncated_file is true).
    """

    estimated_audio_duration_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="estimatedAudioDurationConfidence"),
        pydantic.Field(
            alias="estimatedAudioDurationConfidence",
            description="Our confidence in the duration estimate, on a scale from 0 (not confident) to 1 (very confident). An estimate should have a confidence of at least 0.5 if it is to be shown to users.",
        ),
    ] = None
    """
    Our confidence in the duration estimate, on a scale from 0 (not confident) to 1 (very confident). An estimate should have a confidence of at least 0.5 if it is to be shown to users.
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode",
            description='The spoken language, see i18n/identifiers/languagecode.h and go/gl2014. This may or may not match the language of the written page. (Examples: "en", "sv", "zh-CN").',
        ),
    ] = None
    """
    The spoken language, see i18n/identifiers/languagecode.h and go/gl2014. This may or may not match the language of the written page. (Examples: "en", "sv", "zh-CN").
    """

    num_words: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numWords"),
        pydantic.Field(alias="numWords", description="Total number of recognized words in processed fragment."),
    ] = None
    """
    Total number of recognized words in processed fragment.
    """

    recognizer_accuracy: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="recognizerAccuracy"),
        pydantic.Field(
            alias="recognizerAccuracy",
            description="Measure of the estimated output accuracy from the speech recognition code, from 0 to 1. Based on word-level confidence and possibly other factors.",
        ),
    ] = None
    """
    Measure of the estimated output accuracy from the speech recognition code, from 0 to 1. Based on word-level confidence and possibly other factors.
    """

    speech_duration: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="speechDuration"),
        pydantic.Field(alias="speechDuration", description="Duration of speech in processed fragment, in seconds."),
    ] = None
    """
    Duration of speech in processed fragment, in seconds.
    """

    truncated_file: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="truncatedFile"),
        pydantic.Field(
            alias="truncatedFile",
            description="If true, we may have processed a truncated file (most likely due to a size-cutoff when crawling). As a result, the audio duration is a lower bound and the other fields reflect only the processed prefix of the file.",
        ),
    ] = None
    """
    If true, we may have processed a truncated file (most likely due to a size-cutoff when crawling). As a result, the audio duration is a lower bound and the other fields reflect only the processed prefix of the file.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
