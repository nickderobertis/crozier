

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingConverterRobotsInfoConvertToRobotedReason(enum.StrEnum):
    BLOCKING_HOST = "BLOCKING_HOST"
    EMPTY_PAGE = "EMPTY_PAGE"
    MOBILE_IP_RESTRICTED = "MOBILE_IP_RESTRICTED"
    CLOAKING4XX = "CLOAKING_4XX"
    UNSUPPORTED_PROTOCOL = "UNSUPPORTED_PROTOCOL"

    def visit(
        self,
        blocking_host: typing.Callable[[], T_Result],
        empty_page: typing.Callable[[], T_Result],
        mobile_ip_restricted: typing.Callable[[], T_Result],
        cloaking4xx: typing.Callable[[], T_Result],
        unsupported_protocol: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingConverterRobotsInfoConvertToRobotedReason.BLOCKING_HOST:
            return blocking_host()
        if self is IndexingConverterRobotsInfoConvertToRobotedReason.EMPTY_PAGE:
            return empty_page()
        if self is IndexingConverterRobotsInfoConvertToRobotedReason.MOBILE_IP_RESTRICTED:
            return mobile_ip_restricted()
        if self is IndexingConverterRobotsInfoConvertToRobotedReason.CLOAKING4XX:
            return cloaking4xx()
        if self is IndexingConverterRobotsInfoConvertToRobotedReason.UNSUPPORTED_PROTOCOL:
            return unsupported_protocol()
