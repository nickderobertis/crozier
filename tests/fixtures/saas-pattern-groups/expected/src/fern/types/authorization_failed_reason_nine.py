

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonNine(enum.StrEnum):
    REQUESTED_RESOURCE_DOES_NOT_EXIST = "Requested resource does not exist"

    def visit(self, requested_resource_does_not_exist: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonNine.REQUESTED_RESOURCE_DOES_NOT_EXIST:
            return requested_resource_does_not_exist()
