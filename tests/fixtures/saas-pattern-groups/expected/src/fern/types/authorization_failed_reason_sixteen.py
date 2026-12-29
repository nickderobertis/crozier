

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonSixteen(enum.StrEnum):
    ACCESS_DENIED_FROM_CURRENT_LOCATION = "Access denied from current location"

    def visit(self, access_denied_from_current_location: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonSixteen.ACCESS_DENIED_FROM_CURRENT_LOCATION:
            return access_denied_from_current_location()
