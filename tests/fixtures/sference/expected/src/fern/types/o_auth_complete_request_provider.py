

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OAuthCompleteRequestProvider(enum.StrEnum):
    GOOGLE = "google"
    GITHUB = "github"

    def visit(self, google: typing.Callable[[], T_Result], github: typing.Callable[[], T_Result]) -> T_Result:
        if self is OAuthCompleteRequestProvider.GOOGLE:
            return google()
        if self is OAuthCompleteRequestProvider.GITHUB:
            return github()
