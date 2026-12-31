

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Decimalsnotsupported1Description(enum.StrEnum):
    CURRENCY_DOES_NOT_SUPPORT_DECIMALS_PLEASE_REFER_TO_HTTPS_DEVELOPER_PAYPAL_COM_DOCS_API_REFERENCE_CURRENCY_CODES_FOR_MORE_INFORMATION = "Currency does not support decimals. Please refer to https://developer.paypal.com/docs/api/reference/currency-codes/ for more information."

    def visit(
        self,
        currency_does_not_support_decimals_please_refer_to_https_developer_paypal_com_docs_api_reference_currency_codes_for_more_information: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is Decimalsnotsupported1Description.CURRENCY_DOES_NOT_SUPPORT_DECIMALS_PLEASE_REFER_TO_HTTPS_DEVELOPER_PAYPAL_COM_DOCS_API_REFERENCE_CURRENCY_CODES_FOR_MORE_INFORMATION
        ):
            return currency_does_not_support_decimals_please_refer_to_https_developer_paypal_com_docs_api_reference_currency_codes_for_more_information()
