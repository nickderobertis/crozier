

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApplicationTokenGenerateRequestGrantType(enum.StrEnum):
    CLIENT_CREDENTIALS = "CLIENT_CREDENTIALS"
    TOKEN_EXCHANGE = "TOKEN_EXCHANGE"

    def visit(
        self, client_credentials: typing.Callable[[], T_Result], token_exchange: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ApplicationTokenGenerateRequestGrantType.CLIENT_CREDENTIALS:
            return client_credentials()
        if self is ApplicationTokenGenerateRequestGrantType.TOKEN_EXCHANGE:
            return token_exchange()
