

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RestApiIntegrationIntegrationMethod(enum.StrEnum):
    """
    The REST-credential integration method.
    """

    BRAINTREE = "BRAINTREE"
    PAYPAL = "PAYPAL"
    SDK = "SDK"

    def visit(
        self,
        braintree: typing.Callable[[], T_Result],
        paypal: typing.Callable[[], T_Result],
        sdk: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RestApiIntegrationIntegrationMethod.BRAINTREE:
            return braintree()
        if self is RestApiIntegrationIntegrationMethod.PAYPAL:
            return paypal()
        if self is RestApiIntegrationIntegrationMethod.SDK:
            return sdk()
