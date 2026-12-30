

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AuthenticateRequestProvider(enum.StrEnum):
    GOOGLE = "google"
    MICROSOFT = "microsoft"

    def visit(self, google: typing.Callable[[], T_Result], microsoft: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthenticateRequestProvider.GOOGLE:
            return google()
        if self is AuthenticateRequestProvider.MICROSOFT:
            return microsoft()
