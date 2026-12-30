

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_vidya_video_language_video_language_language import QualityVidyaVideoLanguageVideoLanguageLanguage
from .quality_vidya_video_language_video_language_speech_class import QualityVidyaVideoLanguageVideoLanguageSpeechClass


class QualityVidyaVideoLanguageVideoLanguage(UniversalBaseModel):
    """
    Audio-based language information about a Watch Page. For more information: https://g3doc.corp.google.com/video/timedtext/g3doc/ali.md
    """

    language: typing.Optional[QualityVidyaVideoLanguageVideoLanguageLanguage] = pydantic.Field(default=None)
    """
    Audio language of video classified by Automatic Language Identification. It corresponds to the first language (the highest confidence) in ALIResults.lang_results.
    """

    speech_class: typing_extensions.Annotated[
        typing.Optional[QualityVidyaVideoLanguageVideoLanguageSpeechClass],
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
