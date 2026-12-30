

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataPresence(enum.StrEnum):
    UNDEFINED_PRESENCE = "UNDEFINED_PRESENCE"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    UNKNOWN = "UNKNOWN"
    SHARING_DISABLED = "SHARING_DISABLED"

    def visit(
        self,
        undefined_presence: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        sharing_disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataPresence.UNDEFINED_PRESENCE:
            return undefined_presence()
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataPresence.ACTIVE:
            return active()
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataPresence.INACTIVE:
            return inactive()
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataPresence.UNKNOWN:
            return unknown()
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataPresence.SHARING_DISABLED:
            return sharing_disabled()
