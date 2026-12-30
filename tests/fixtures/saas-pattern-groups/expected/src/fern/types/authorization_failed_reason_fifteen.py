

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonFifteen(enum.StrEnum):
    ACCESS_DENIED_FROM_CURRENT_IP_ADDRESS = "Access denied from current IP address"

    def visit(self, access_denied_from_current_ip_address: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonFifteen.ACCESS_DENIED_FROM_CURRENT_IP_ADDRESS:
            return access_denied_from_current_ip_address()
