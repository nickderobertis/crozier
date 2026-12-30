

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiGuestAccessOutputGuestAccessOnYoutube(enum.StrEnum):
    UNKNOWN_GUEST_ACCESS = "UNKNOWN_GUEST_ACCESS"
    USE_DEFAULT_ACCOUNT_FOR_GUEST = "USE_DEFAULT_ACCOUNT_FOR_GUEST"
    DISABLED_FOR_GUEST = "DISABLED_FOR_GUEST"

    def visit(
        self,
        unknown_guest_access: typing.Callable[[], T_Result],
        use_default_account_for_guest: typing.Callable[[], T_Result],
        disabled_for_guest: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiGuestAccessOutputGuestAccessOnYoutube.UNKNOWN_GUEST_ACCESS:
            return unknown_guest_access()
        if self is AssistantApiGuestAccessOutputGuestAccessOnYoutube.USE_DEFAULT_ACCOUNT_FOR_GUEST:
            return use_default_account_for_guest()
        if self is AssistantApiGuestAccessOutputGuestAccessOnYoutube.DISABLED_FOR_GUEST:
            return disabled_for_guest()
