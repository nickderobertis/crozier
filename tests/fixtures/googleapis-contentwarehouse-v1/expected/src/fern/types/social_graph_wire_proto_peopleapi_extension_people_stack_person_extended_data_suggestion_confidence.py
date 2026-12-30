

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataSuggestionConfidence(enum.StrEnum):
    CONFIDENCE_UNSPECIFIED = "CONFIDENCE_UNSPECIFIED"
    CONFIDENCE_LOW = "CONFIDENCE_LOW"
    CONFIDENCE_MEDIUM = "CONFIDENCE_MEDIUM"
    CONFIDENCE_HIGH = "CONFIDENCE_HIGH"

    def visit(
        self,
        confidence_unspecified: typing.Callable[[], T_Result],
        confidence_low: typing.Callable[[], T_Result],
        confidence_medium: typing.Callable[[], T_Result],
        confidence_high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataSuggestionConfidence.CONFIDENCE_UNSPECIFIED
        ):
            return confidence_unspecified()
        if (
            self
            is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataSuggestionConfidence.CONFIDENCE_LOW
        ):
            return confidence_low()
        if (
            self
            is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataSuggestionConfidence.CONFIDENCE_MEDIUM
        ):
            return confidence_medium()
        if (
            self
            is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataSuggestionConfidence.CONFIDENCE_HIGH
        ):
            return confidence_high()
