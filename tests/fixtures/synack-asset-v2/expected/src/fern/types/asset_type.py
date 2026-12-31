

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetType(enum.StrEnum):
    CLOUDACCOUNT = "cloudaccount"
    HOST = "host"
    NETWORK = "network"
    MOBILEAPP = "mobileapp"
    WEBAPP = "webapp"

    def visit(
        self,
        cloudaccount: typing.Callable[[], T_Result],
        host: typing.Callable[[], T_Result],
        network: typing.Callable[[], T_Result],
        mobileapp: typing.Callable[[], T_Result],
        webapp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetType.CLOUDACCOUNT:
            return cloudaccount()
        if self is AssetType.HOST:
            return host()
        if self is AssetType.NETWORK:
            return network()
        if self is AssetType.MOBILEAPP:
            return mobileapp()
        if self is AssetType.WEBAPP:
            return webapp()
