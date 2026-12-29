

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .speech_s3language_identification_result_top_language_confidence import (
    SpeechS3LanguageIdentificationResultTopLanguageConfidence,
)
from .speech_s3locale import SpeechS3Locale


class SpeechS3LanguageIdentificationResult(UniversalBaseModel):
    """
    Response proto for the LangId service running on a Greco server in prod. Next Tag: 6
    """

    end_time_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTimeUsec"),
        pydantic.Field(
            alias="endTimeUsec",
            description="The end time of the input audio that this result refers to. This value should increase across LanguageIdentificationResult emitted by the Greco server running LangId, and reflects the server having processed more of the input audio.",
        ),
    ] = None
    """
    The end time of the input audio that this result refers to. This value should increase across LanguageIdentificationResult emitted by the Greco server running LangId, and reflects the server having processed more of the input audio.
    """

    ranked_top_supported_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[SpeechS3Locale]],
        FieldMetadata(alias="rankedTopSupportedLanguages"),
        pydantic.Field(
            alias="rankedTopSupportedLanguages",
            description="Ranked list of top-N language codes. Ranking is based on ConfidenceIntervals of supported languages, and N is defined in the LanguageIdentificationConfig.",
        ),
    ] = None
    """
    Ranked list of top-N language codes. Ranking is based on ConfidenceIntervals of supported languages, and N is defined in the LanguageIdentificationConfig.
    """

    start_time_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimeUsec"),
        pydantic.Field(
            alias="startTimeUsec",
            description="Global start time. This value should be fixed across all LanguageIdentificationResults for a given utterance.",
        ),
    ] = None
    """
    Global start time. This value should be fixed across all LanguageIdentificationResults for a given utterance.
    """

    top_language_confidence: typing_extensions.Annotated[
        typing.Optional[SpeechS3LanguageIdentificationResultTopLanguageConfidence],
        FieldMetadata(alias="topLanguageConfidence"),
        pydantic.Field(
            alias="topLanguageConfidence", description="Confidence interval of the top recognized language."
        ),
    ] = None
    """
    Confidence interval of the top recognized language.
    """

    voiced_utterance: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="voicedUtterance"),
        pydantic.Field(
            alias="voicedUtterance",
            description="Identifies when the provided audio sample does or doesn't contain voiced samples. E.g. an unvoice utterance happens when the EOS signal is received before any frame because all frames were filtered by the endpointer. For events where voiced_utterance is false, ranked_top_supported_languages is defined but scores are not to be trusted. All LanguageIdentificationResults contains a valid value of voiced_utterance.",
        ),
    ] = None
    """
    Identifies when the provided audio sample does or doesn't contain voiced samples. E.g. an unvoice utterance happens when the EOS signal is received before any frame because all frames were filtered by the endpointer. For events where voiced_utterance is false, ranked_top_supported_languages is defined but scores are not to be trusted. All LanguageIdentificationResults contains a valid value of voiced_utterance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
