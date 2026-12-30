

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthStrategy(enum.StrEnum):
    OAUTH_GOOGLE = "oauth_google"
    OAUTH_MOCK = "oauth_mock"

    def visit(self, oauth_google: typing.Callable[[], T_Result], oauth_mock: typing.Callable[[], T_Result]) -> T_Result:
        if self is OauthStrategy.OAUTH_GOOGLE:
            return oauth_google()
        if self is OauthStrategy.OAUTH_MOCK:
            return oauth_mock()
