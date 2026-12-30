

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSupportedFeaturesLaunchKeyboardSupported(enum.StrEnum):
    """
    Which way of launching the keyboard the client supports.
    """

    LAUNCH_KEYBOARD_UNSUPPORTED = "LAUNCH_KEYBOARD_UNSUPPORTED"
    OPA_ANDROID_LAUNCH_KEYBOARD_URI = "OPA_ANDROID_LAUNCH_KEYBOARD_URI"

    def visit(
        self,
        launch_keyboard_unsupported: typing.Callable[[], T_Result],
        opa_android_launch_keyboard_uri: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSupportedFeaturesLaunchKeyboardSupported.LAUNCH_KEYBOARD_UNSUPPORTED:
            return launch_keyboard_unsupported()
        if self is AssistantApiSupportedFeaturesLaunchKeyboardSupported.OPA_ANDROID_LAUNCH_KEYBOARD_URI:
            return opa_android_launch_keyboard_uri()
