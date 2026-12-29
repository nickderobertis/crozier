

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lingua_language_detection_raw_response import LinguaLanguageDetectionRawResponse
from .money import Money


class LinguaLanguageDetectionResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    How many languages were detected
    """

    passed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Passes if the detected language on the output matches the detected language on the input, or if the output matches the expected language
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short human-readable description of the result
    """

    cost: typing.Optional[Money] = None
    raw_response: LinguaLanguageDetectionRawResponse

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
