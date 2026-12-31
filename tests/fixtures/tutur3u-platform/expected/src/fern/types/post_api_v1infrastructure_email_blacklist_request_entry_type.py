

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiV1InfrastructureEmailBlacklistRequestEntryType(enum.StrEnum):
    EMAIL = "email"
    DOMAIN = "domain"

    def visit(self, email: typing.Callable[[], T_Result], domain: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostApiV1InfrastructureEmailBlacklistRequestEntryType.EMAIL:
            return email()
        if self is PostApiV1InfrastructureEmailBlacklistRequestEntryType.DOMAIN:
            return domain()
