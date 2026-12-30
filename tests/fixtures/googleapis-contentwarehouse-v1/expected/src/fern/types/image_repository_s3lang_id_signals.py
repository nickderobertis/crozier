

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_s3lang_id_debugging_info import ImageRepositoryS3LangIdDebuggingInfo
from .speech_s3language_identification_result import SpeechS3LanguageIdentificationResult
from .video_timedtext_s4ali_results import VideoTimedtextS4AliResults


class ImageRepositoryS3LangIdSignals(UniversalBaseModel):
    """
    Next Tag: 10
    """

    contains_speech: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="containsSpeech"),
        pydantic.Field(alias="containsSpeech", description="Whether this audio chunk has speech or not."),
    ] = None
    """
    Whether this audio chunk has speech or not.
    """

    debugging_info: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryS3LangIdDebuggingInfo],
        FieldMetadata(alias="debuggingInfo"),
        pydantic.Field(alias="debuggingInfo"),
    ] = None
    end_sec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endSec"), pydantic.Field(alias="endSec")
    ] = None
    langid_result: typing_extensions.Annotated[
        typing.Optional[SpeechS3LanguageIdentificationResult],
        FieldMetadata(alias="langidResult"),
        pydantic.Field(
            alias="langidResult", description="S3 langID result. We keep langid_result even if contains_speech = false."
        ),
    ] = None
    """
    S3 langID result. We keep langid_result even if contains_speech = false.
    """

    language_identification: typing_extensions.Annotated[
        typing.Optional[VideoTimedtextS4AliResults],
        FieldMetadata(alias="languageIdentification"),
        pydantic.Field(
            alias="languageIdentification",
            description="Converted version of the langid_result field, so that we have the YT compatible version of the langID result.",
        ),
    ] = None
    """
    Converted version of the langid_result field, so that we have the YT compatible version of the langID result.
    """

    model_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelVersion"),
        pydantic.Field(alias="modelVersion", description="The version of the model used for S3 LangID service."),
    ] = None
    """
    The version of the model used for S3 LangID service.
    """

    speech_frame_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="speechFrameCount"), pydantic.Field(alias="speechFrameCount")
    ] = None
    start_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startSec"),
        pydantic.Field(
            alias="startSec",
            description="The audio chunk which corresponds to this langID result expressed as a start_sec and end_sec.",
        ),
    ] = None
    """
    The audio chunk which corresponds to this langID result expressed as a start_sec and end_sec.
    """

    total_frame_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalFrameCount"),
        pydantic.Field(
            alias="totalFrameCount",
            description="Count the number of total frames in the audio chunk as well as the number of speech frames.",
        ),
    ] = None
    """
    Count the number of total frames in the audio chunk as well as the number of speech frames.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
