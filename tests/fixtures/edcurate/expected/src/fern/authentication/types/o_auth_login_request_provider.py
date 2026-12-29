

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class OAuthLoginRequestProvider(enum.StrEnum):
    GOOGLE = "google"
    GITHUB = "github"
    FACEBOOK = "facebook"

    def visit(
        self,
        google: typing.Callable[[], T_Result],
        github: typing.Callable[[], T_Result],
        facebook: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OAuthLoginRequestProvider.GOOGLE:
            return google()
        if self is OAuthLoginRequestProvider.GITHUB:
            return github()
        if self is OAuthLoginRequestProvider.FACEBOOK:
            return facebook()
