

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataDndState(enum.StrEnum):
    UNKNOWN_DND_STATE = "UNKNOWN_DND_STATE"
    AVAILABLE = "AVAILABLE"
    DND = "DND"

    def visit(
        self,
        unknown_dnd_state: typing.Callable[[], T_Result],
        available: typing.Callable[[], T_Result],
        dnd: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataDndState.UNKNOWN_DND_STATE:
            return unknown_dnd_state()
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataDndState.AVAILABLE:
            return available()
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataDndState.DND:
            return dnd()
