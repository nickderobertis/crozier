

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BaseEndpointType(enum.StrEnum):
    IP = "IP"
    URL = "URL"

    def visit(self, ip: typing.Callable[[], T_Result], url: typing.Callable[[], T_Result]) -> T_Result:
        if self is BaseEndpointType.IP:
            return ip()
        if self is BaseEndpointType.URL:
            return url()
