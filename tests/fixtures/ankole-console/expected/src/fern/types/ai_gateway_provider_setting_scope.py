

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AiGatewayProviderSettingScope(enum.StrEnum):
    CONNECTION = "connection"
    CREDENTIAL = "credential"
    REQUEST = "request"

    def visit(
        self,
        connection: typing.Callable[[], T_Result],
        credential: typing.Callable[[], T_Result],
        request: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AiGatewayProviderSettingScope.CONNECTION:
            return connection()
        if self is AiGatewayProviderSettingScope.CREDENTIAL:
            return credential()
        if self is AiGatewayProviderSettingScope.REQUEST:
            return request()
