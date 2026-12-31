

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThrottlingPolicyPolicyLevel(enum.StrEnum):
    APPLICATION = "application"
    SUBSCRIPTION = "subscription"

    def visit(
        self, application: typing.Callable[[], T_Result], subscription: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ThrottlingPolicyPolicyLevel.APPLICATION:
            return application()
        if self is ThrottlingPolicyPolicyLevel.SUBSCRIPTION:
            return subscription()
