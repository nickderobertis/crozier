

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneralNameType(enum.StrEnum):
    DNS = "dns"
    EMAIL = "email"
    IP = "ip"
    URI = "uri"
    OTHER_NAME = "otherName"
    DIRECTORY_NAME = "directoryName"
    REGISTERED_ID = "registeredId"

    def visit(
        self,
        dns: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        ip: typing.Callable[[], T_Result],
        uri: typing.Callable[[], T_Result],
        other_name: typing.Callable[[], T_Result],
        directory_name: typing.Callable[[], T_Result],
        registered_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeneralNameType.DNS:
            return dns()
        if self is GeneralNameType.EMAIL:
            return email()
        if self is GeneralNameType.IP:
            return ip()
        if self is GeneralNameType.URI:
            return uri()
        if self is GeneralNameType.OTHER_NAME:
            return other_name()
        if self is GeneralNameType.DIRECTORY_NAME:
            return directory_name()
        if self is GeneralNameType.REGISTERED_ID:
            return registered_id()
