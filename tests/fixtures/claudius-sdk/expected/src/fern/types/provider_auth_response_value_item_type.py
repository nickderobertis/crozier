

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderAuthResponseValueItemType(enum.StrEnum):
    OAUTH = "oauth"
    API = "api"

    def visit(self, oauth: typing.Callable[[], T_Result], api: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderAuthResponseValueItemType.OAUTH:
            return oauth()
        if self is ProviderAuthResponseValueItemType.API:
            return api()
