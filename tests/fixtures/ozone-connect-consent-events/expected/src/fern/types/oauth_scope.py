

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    PLACEHOLDER = "placeholder"
    """
    Placeholder for scopes, which are set by the LFI during onboarding
    """

    def visit(self, placeholder: typing.Callable[[], T_Result]) -> T_Result:
        if self is OauthScope.PLACEHOLDER:
            return placeholder()
