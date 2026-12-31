

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Invalidcurrencycode1Description(enum.StrEnum):
    CURRENCY_CODE_IS_INVALID_OR_IS_NOT_CURRENTLY_SUPPORTED_PLEASE_REFER_HTTPS_DEVELOPER_PAYPAL_COM_DOCS_API_REFERENCE_CURRENCY_CODES_FOR_LIST_OF_SUPPORTED_CURRENCY_CODES = "Currency code is invalid or is not currently supported. Please refer https://developer.paypal.com/docs/api/reference/currency-codes/ for list of supported currency codes."

    def visit(
        self,
        currency_code_is_invalid_or_is_not_currently_supported_please_refer_https_developer_paypal_com_docs_api_reference_currency_codes_for_list_of_supported_currency_codes: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is Invalidcurrencycode1Description.CURRENCY_CODE_IS_INVALID_OR_IS_NOT_CURRENTLY_SUPPORTED_PLEASE_REFER_HTTPS_DEVELOPER_PAYPAL_COM_DOCS_API_REFERENCE_CURRENCY_CODES_FOR_LIST_OF_SUPPORTED_CURRENCY_CODES
        ):
            return currency_code_is_invalid_or_is_not_currently_supported_please_refer_https_developer_paypal_com_docs_api_reference_currency_codes_for_list_of_supported_currency_codes()
