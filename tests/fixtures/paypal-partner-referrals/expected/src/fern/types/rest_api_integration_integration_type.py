

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RestApiIntegrationIntegrationType(enum.StrEnum):
    """
    The type of REST-endpoint integration. To integrate with Braintree v.zero for PayPal REST endpoints, specify `third_party_details`.
    """

    FIRST_PARTY = "FIRST_PARTY"
    THIRD_PARTY = "THIRD_PARTY"

    def visit(self, first_party: typing.Callable[[], T_Result], third_party: typing.Callable[[], T_Result]) -> T_Result:
        if self is RestApiIntegrationIntegrationType.FIRST_PARTY:
            return first_party()
        if self is RestApiIntegrationIntegrationType.THIRD_PARTY:
            return third_party()
