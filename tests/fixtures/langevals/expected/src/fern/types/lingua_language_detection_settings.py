

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lingua_language_detection_settings_check_for import LinguaLanguageDetectionSettingsCheckFor
from .lingua_language_detection_settings_expected_language import LinguaLanguageDetectionSettingsExpectedLanguage


class LinguaLanguageDetectionSettings(UniversalBaseModel):
    check_for: typing.Optional[LinguaLanguageDetectionSettingsCheckFor] = pydantic.Field(default=None)
    """
    What should be checked
    """

    expected_language: typing.Optional[LinguaLanguageDetectionSettingsExpectedLanguage] = pydantic.Field(default=None)
    """
    The specific language that the output is expected to be
    """

    min_words: typing.Optional[int] = pydantic.Field(default=None)
    """
    Minimum number of words to check, as the language detection can be unreliable for very short texts. Inputs shorter than the minimum will be skipped.
    """

    threshold: typing.Optional[float] = pydantic.Field(default=None)
    """
    Minimum confidence threshold for the language detection. If the confidence is lower than this, the evaluation will be skipped.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
