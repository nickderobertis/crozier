

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IpAddressKinds(enum.StrEnum):
    """
    Enum to differentiate between numerous kinds of IpAddresses
    """

    STATIC = "static"
    DYNAMIC = "dynamic"
    FIX = "fix"
    LINK_LOCAL = "link-local"

    def visit(
        self,
        static: typing.Callable[[], T_Result],
        dynamic: typing.Callable[[], T_Result],
        fix: typing.Callable[[], T_Result],
        link_local: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IpAddressKinds.STATIC:
            return static()
        if self is IpAddressKinds.DYNAMIC:
            return dynamic()
        if self is IpAddressKinds.FIX:
            return fix()
        if self is IpAddressKinds.LINK_LOCAL:
            return link_local()
