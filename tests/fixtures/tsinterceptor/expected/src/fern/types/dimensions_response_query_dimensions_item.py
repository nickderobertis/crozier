

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DimensionsResponseQueryDimensionsItem(enum.StrEnum):
    SERVER_NAME = "serverName"
    USER_ID = "userId"
    CLIENT_ID = "clientId"
    METHOD = "method"
    SOURCE_IP = "sourceIP"

    def visit(
        self,
        server_name: typing.Callable[[], T_Result],
        user_id: typing.Callable[[], T_Result],
        client_id: typing.Callable[[], T_Result],
        method: typing.Callable[[], T_Result],
        source_ip: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DimensionsResponseQueryDimensionsItem.SERVER_NAME:
            return server_name()
        if self is DimensionsResponseQueryDimensionsItem.USER_ID:
            return user_id()
        if self is DimensionsResponseQueryDimensionsItem.CLIENT_ID:
            return client_id()
        if self is DimensionsResponseQueryDimensionsItem.METHOD:
            return method()
        if self is DimensionsResponseQueryDimensionsItem.SOURCE_IP:
            return source_ip()
