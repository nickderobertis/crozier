

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonEight(enum.StrEnum):
    USER_LACKS_REQUIRED_PERMISSIONS = "User lacks required permissions"

    def visit(self, user_lacks_required_permissions: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonEight.USER_LACKS_REQUIRED_PERMISSIONS:
            return user_lacks_required_permissions()
