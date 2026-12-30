

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiProactiveOutputPhotosProactive(enum.StrEnum):
    """
    Allows displaying photos content on Dragonglass proactive surfaces. This is a sub bit of the device-wide PR bit - the device-wide PR bit must be enabled AND this vertical sub bit must be enabled for photos content to be shown on Dragonglass surfaces. This bit will be available on all Dragonglass surfaces that have the proactive-bit enabled. If the proactive-bit is not enabled or it's not a Dragonglass surface, then we do not show proactive photos content at all, nor allow access to this setting. See go/opa-photos-sg-settings for more details.
    """

    UNKNOWN_PHOTOS_PROACTIVE_OUTPUT = "UNKNOWN_PHOTOS_PROACTIVE_OUTPUT"
    NO_PHOTOS_PROACTIVE_OUTPUT = "NO_PHOTOS_PROACTIVE_OUTPUT"
    ALL_PHOTOS_PROACTIVE_OUTPUT = "ALL_PHOTOS_PROACTIVE_OUTPUT"

    def visit(
        self,
        unknown_photos_proactive_output: typing.Callable[[], T_Result],
        no_photos_proactive_output: typing.Callable[[], T_Result],
        all_photos_proactive_output: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiProactiveOutputPhotosProactive.UNKNOWN_PHOTOS_PROACTIVE_OUTPUT:
            return unknown_photos_proactive_output()
        if self is AssistantApiProactiveOutputPhotosProactive.NO_PHOTOS_PROACTIVE_OUTPUT:
            return no_photos_proactive_output()
        if self is AssistantApiProactiveOutputPhotosProactive.ALL_PHOTOS_PROACTIVE_OUTPUT:
            return all_photos_proactive_output()
