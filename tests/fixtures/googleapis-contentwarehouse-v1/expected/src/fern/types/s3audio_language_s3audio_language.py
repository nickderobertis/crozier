

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .s3audio_language_s3audio_language_language import S3AudioLanguageS3AudioLanguageLanguage
from .s3audio_language_s3audio_language_language_confidence import S3AudioLanguageS3AudioLanguageLanguageConfidence
from .s3audio_language_s3audio_language_speech_class import S3AudioLanguageS3AudioLanguageSpeechClass


class S3AudioLanguageS3AudioLanguage(UniversalBaseModel):
    """
    S3 based Audio language information about a Watch Page.
    """

    language: typing.Optional[S3AudioLanguageS3AudioLanguageLanguage] = pydantic.Field(default=None)
    """
    Audio language of video classified by Automatic Language Identification. It corresponds to the langid_result in S3LangIdSignals.
    """

    language_confidence: typing_extensions.Annotated[
        typing.Optional[S3AudioLanguageS3AudioLanguageLanguageConfidence],
        FieldMetadata(alias="languageConfidence"),
        pydantic.Field(alias="languageConfidence", description="Confidence interval of the recognized language."),
    ] = None
    """
    Confidence interval of the recognized language.
    """

    speech_class: typing_extensions.Annotated[
        typing.Optional[S3AudioLanguageS3AudioLanguageSpeechClass],
        FieldMetadata(alias="speechClass"),
        pydantic.Field(alias="speechClass", description="Type of detected speech."),
    ] = None
    """
    Type of detected speech.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
