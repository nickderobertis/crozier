

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorResponseError(enum.StrEnum):
    ACCOUNT_INACTIVE = "accountInactive"
    API_LIMIT_EXCEEDED = "apiLimitExceeded"
    AUTHENTICATION_ERROR = "authenticationError"
    INSUFFICIENT_FUNDS = "insufficientFunds"
    INVALID_ACCOUNT = "invalidAccount"
    INVALID_AMOUNT = "invalidAmount"
    INVALID_ARGUMENT = "invalidArgument"
    INVALID_UNIT = "invalidUnit"
    JSON_PARSE_ERROR = "jsonParseError"
    MARKET_UNAVAILABLE = "marketUnavailable"
    NONCE_BELOW_THRESHOLD = "nonceBelowThreshold"
    NONCE_DUPLICATE = "nonceDuplicate"
    NOT_FOUND = "notFound"
    REQUIRED_ARGUMENT_MISSING = "requiredArgumentMissing"
    SERVER_ERROR = "serverError"
    UNAVAILABLE = "unavailable"
    UNKNOWN_ERROR = "unknownError"

    def visit(
        self,
        account_inactive: typing.Callable[[], T_Result],
        api_limit_exceeded: typing.Callable[[], T_Result],
        authentication_error: typing.Callable[[], T_Result],
        insufficient_funds: typing.Callable[[], T_Result],
        invalid_account: typing.Callable[[], T_Result],
        invalid_amount: typing.Callable[[], T_Result],
        invalid_argument: typing.Callable[[], T_Result],
        invalid_unit: typing.Callable[[], T_Result],
        json_parse_error: typing.Callable[[], T_Result],
        market_unavailable: typing.Callable[[], T_Result],
        nonce_below_threshold: typing.Callable[[], T_Result],
        nonce_duplicate: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        required_argument_missing: typing.Callable[[], T_Result],
        server_error: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
        unknown_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorResponseError.ACCOUNT_INACTIVE:
            return account_inactive()
        if self is ErrorResponseError.API_LIMIT_EXCEEDED:
            return api_limit_exceeded()
        if self is ErrorResponseError.AUTHENTICATION_ERROR:
            return authentication_error()
        if self is ErrorResponseError.INSUFFICIENT_FUNDS:
            return insufficient_funds()
        if self is ErrorResponseError.INVALID_ACCOUNT:
            return invalid_account()
        if self is ErrorResponseError.INVALID_AMOUNT:
            return invalid_amount()
        if self is ErrorResponseError.INVALID_ARGUMENT:
            return invalid_argument()
        if self is ErrorResponseError.INVALID_UNIT:
            return invalid_unit()
        if self is ErrorResponseError.JSON_PARSE_ERROR:
            return json_parse_error()
        if self is ErrorResponseError.MARKET_UNAVAILABLE:
            return market_unavailable()
        if self is ErrorResponseError.NONCE_BELOW_THRESHOLD:
            return nonce_below_threshold()
        if self is ErrorResponseError.NONCE_DUPLICATE:
            return nonce_duplicate()
        if self is ErrorResponseError.NOT_FOUND:
            return not_found()
        if self is ErrorResponseError.REQUIRED_ARGUMENT_MISSING:
            return required_argument_missing()
        if self is ErrorResponseError.SERVER_ERROR:
            return server_error()
        if self is ErrorResponseError.UNAVAILABLE:
            return unavailable()
        if self is ErrorResponseError.UNKNOWN_ERROR:
            return unknown_error()
