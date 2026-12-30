

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiEmailClassification(enum.StrEnum):
    EMAIL_CLASSIFICATION_UNKNOWN = "EMAIL_CLASSIFICATION_UNKNOWN"
    SIGNUP_EMAIL = "SIGNUP_EMAIL"

    def visit(
        self, email_classification_unknown: typing.Callable[[], T_Result], signup_email: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiEmailClassification.EMAIL_CLASSIFICATION_UNKNOWN:
            return email_classification_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiEmailClassification.SIGNUP_EMAIL:
            return signup_email()
