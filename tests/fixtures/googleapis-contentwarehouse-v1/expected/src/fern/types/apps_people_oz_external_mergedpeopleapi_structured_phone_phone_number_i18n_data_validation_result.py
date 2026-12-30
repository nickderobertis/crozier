

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    IS_POSSIBLE = "IS_POSSIBLE"
    INVALID_COUNTRY_CODE = "INVALID_COUNTRY_CODE"
    TOO_SHORT = "TOO_SHORT"
    TOO_LONG = "TOO_LONG"
    IS_POSSIBLE_LOCAL_ONLY = "IS_POSSIBLE_LOCAL_ONLY"
    INVALID_LENGTH = "INVALID_LENGTH"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        is_possible: typing.Callable[[], T_Result],
        invalid_country_code: typing.Callable[[], T_Result],
        too_short: typing.Callable[[], T_Result],
        too_long: typing.Callable[[], T_Result],
        is_possible_local_only: typing.Callable[[], T_Result],
        invalid_length: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult.IS_POSSIBLE:
            return is_possible()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult.INVALID_COUNTRY_CODE
        ):
            return invalid_country_code()
        if self is AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult.TOO_SHORT:
            return too_short()
        if self is AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult.TOO_LONG:
            return too_long()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult.IS_POSSIBLE_LOCAL_ONLY
        ):
            return is_possible_local_only()
        if self is AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult.INVALID_LENGTH:
            return invalid_length()
