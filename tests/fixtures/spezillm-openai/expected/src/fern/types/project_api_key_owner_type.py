

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectApiKeyOwnerType(enum.StrEnum):
    """
    `user` or `service_account`
    """

    USER = "user"
    SERVICE_ACCOUNT = "service_account"

    def visit(self, user: typing.Callable[[], T_Result], service_account: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectApiKeyOwnerType.USER:
            return user()
        if self is ProjectApiKeyOwnerType.SERVICE_ACCOUNT:
            return service_account()
