

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aws_comprehend_entity_types import AwsComprehendEntityTypes
from .aws_comprehend_pii_detection_settings_aws_region import AwsComprehendPiiDetectionSettingsAwsRegion
from .aws_comprehend_pii_detection_settings_language_code import AwsComprehendPiiDetectionSettingsLanguageCode


class AwsComprehendPiiDetectionSettings(UniversalBaseModel):
    entity_types: typing.Optional[AwsComprehendEntityTypes] = pydantic.Field(default=None)
    """
    The types of PII to check for in the input.
    """

    language_code: typing.Optional[AwsComprehendPiiDetectionSettingsLanguageCode] = pydantic.Field(default=None)
    """
    The language code of the input text for better PII detection, defaults to english.
    """

    min_confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    The minimum confidence required for failing the evaluation on a PII match.
    """

    aws_region: typing.Optional[AwsComprehendPiiDetectionSettingsAwsRegion] = pydantic.Field(default=None)
    """
    The AWS region to use for running the PII detection, defaults to eu-central-1 for GDPR compliance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
