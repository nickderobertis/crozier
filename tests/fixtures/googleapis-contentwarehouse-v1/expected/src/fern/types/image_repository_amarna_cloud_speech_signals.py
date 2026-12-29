

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_language_identification_result import ImageRepositoryLanguageIdentificationResult
from .image_repository_s3recognizer_metadata_response import ImageRepositoryS3RecognizerMetadataResponse
from .image_repository_speech_recognition_result import ImageRepositorySpeechRecognitionResult
from .pseudo_video_data import PseudoVideoData


class ImageRepositoryAmarnaCloudSpeechSignals(UniversalBaseModel):
    """
    Next Tag: 10
    """

    duplicate_of_yt_s3asr: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="duplicateOfYtS3Asr"),
        pydantic.Field(
            alias="duplicateOfYtS3Asr",
            description="If this field is set to true, it means that Youtube already processed the ASR from S3 for the langID. Please find the ASR result from transcript_asr in google3/image/repository/proto/video_search.proto instead.",
        ),
    ] = None
    """
    If this field is set to true, it means that Youtube already processed the ASR from S3 for the langID. Please find the ASR result from transcript_asr in google3/image/repository/proto/video_search.proto instead.
    """

    lang_without_locale: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="langWithoutLocale"),
        pydantic.Field(
            alias="langWithoutLocale",
            description="DEPRECATED: Please switch to `langid_input`. The language id input for creating this ASR without regional info. Same format as in go/ytlangid. This field is populated in Kronos Amarna Cloud Speech operator and passed to Amarna, but it is cleared before stored in Amarna's metadata table.",
        ),
    ] = None
    """
    DEPRECATED: Please switch to `langid_input`. The language id input for creating this ASR without regional info. Same format as in go/ytlangid. This field is populated in Kronos Amarna Cloud Speech operator and passed to Amarna, but it is cleared before stored in Amarna's metadata table.
    """

    langid_input: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryLanguageIdentificationResult],
        FieldMetadata(alias="langidInput"),
        pydantic.Field(
            alias="langidInput",
            description="The language identification input used to generate this ASR. This field is populated in Kronos Amarna Cloud Speech operator and passed to Amarna, but cleared before stored in Amarna's metadata table.",
        ),
    ] = None
    """
    The language identification input used to generate this ASR. This field is populated in Kronos Amarna Cloud Speech operator and passed to Amarna, but cleared before stored in Amarna's metadata table.
    """

    model_identifier: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="modelIdentifier"), pydantic.Field(alias="modelIdentifier")
    ] = None
    results: typing.Optional[typing.List[ImageRepositorySpeechRecognitionResult]] = pydantic.Field(default=None)
    """
    Raw results from Cloud Speech API
    """

    s3recognizer_metadata_response: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryS3RecognizerMetadataResponse],
        FieldMetadata(alias="s3RecognizerMetadataResponse"),
        pydantic.Field(alias="s3RecognizerMetadataResponse", description="The metadata about the S3 recognizer used."),
    ] = None
    """
    The metadata about the S3 recognizer used.
    """

    transcript_asr: typing_extensions.Annotated[
        typing.Optional[PseudoVideoData],
        FieldMetadata(alias="transcriptAsr"),
        pydantic.Field(
            alias="transcriptAsr",
            description="This field contains full (stitched) transcription, word-level time offset , and word-level byte offset. The value of this field is derived from the SpeechRecognitionResult field above.",
        ),
    ] = None
    """
    This field contains full (stitched) transcription, word-level time offset , and word-level byte offset. The value of this field is derived from the SpeechRecognitionResult field above.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
