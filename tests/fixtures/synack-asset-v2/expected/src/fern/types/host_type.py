

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HostType(enum.StrEnum):
    IP = "ip"
    CIDR = "cidr"
    FQDN = "fqdn"
    AS = "as"

    def visit(
        self,
        ip: typing.Callable[[], T_Result],
        cidr: typing.Callable[[], T_Result],
        fqdn: typing.Callable[[], T_Result],
        as_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HostType.IP:
            return ip()
        if self is HostType.CIDR:
            return cidr()
        if self is HostType.FQDN:
            return fqdn()
        if self is HostType.AS:
            return as_()
