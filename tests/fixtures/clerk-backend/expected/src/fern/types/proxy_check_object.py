

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProxyCheckObject(enum.StrEnum):
    PROXY_CHECK = "proxy_check"

    def visit(self, proxy_check: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProxyCheckObject.PROXY_CHECK:
            return proxy_check()
