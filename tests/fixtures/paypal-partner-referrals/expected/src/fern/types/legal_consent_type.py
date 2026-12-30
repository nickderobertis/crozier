

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LegalConsentType(enum.StrEnum):
    """
    The type of consent. `SHARE_DATA_CONSENT` gives consent to you to share your customer's data with PayPal.
    """

    SHARE_DATA_CONSENT = "SHARE_DATA_CONSENT"

    def visit(self, share_data_consent: typing.Callable[[], T_Result]) -> T_Result:
        if self is LegalConsentType.SHARE_DATA_CONSENT:
            return share_data_consent()
