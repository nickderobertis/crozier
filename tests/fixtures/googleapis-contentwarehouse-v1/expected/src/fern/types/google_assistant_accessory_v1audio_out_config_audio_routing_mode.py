

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantAccessoryV1AudioOutConfigAudioRoutingMode(enum.StrEnum):
    """
    Current audio routing on the device while issuing the query.
    """

    AUDIO_ROUTING_MODE_UNSPECIFIED = "AUDIO_ROUTING_MODE_UNSPECIFIED"
    BLUETOOTH_HEADPHONES = "BLUETOOTH_HEADPHONES"

    def visit(
        self,
        audio_routing_mode_unspecified: typing.Callable[[], T_Result],
        bluetooth_headphones: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantAccessoryV1AudioOutConfigAudioRoutingMode.AUDIO_ROUTING_MODE_UNSPECIFIED:
            return audio_routing_mode_unspecified()
        if self is GoogleAssistantAccessoryV1AudioOutConfigAudioRoutingMode.BLUETOOTH_HEADPHONES:
            return bluetooth_headphones()
