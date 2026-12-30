

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantTeleportTeleportNicknameSignalsNicknameTier(enum.StrEnum):
    """
    The tier of the nickname.
    """

    UNKNOWN = "UNKNOWN"
    UNRESTRICTED = "UNRESTRICTED"
    INTENT_REQUIRED = "INTENT_REQUIRED"
    APP_PHRASE_REQUIRED = "APP_PHRASE_REQUIRED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        unrestricted: typing.Callable[[], T_Result],
        intent_required: typing.Callable[[], T_Result],
        app_phrase_required: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantTeleportTeleportNicknameSignalsNicknameTier.UNKNOWN:
            return unknown()
        if self is AssistantTeleportTeleportNicknameSignalsNicknameTier.UNRESTRICTED:
            return unrestricted()
        if self is AssistantTeleportTeleportNicknameSignalsNicknameTier.INTENT_REQUIRED:
            return intent_required()
        if self is AssistantTeleportTeleportNicknameSignalsNicknameTier.APP_PHRASE_REQUIRED:
            return app_phrase_required()
