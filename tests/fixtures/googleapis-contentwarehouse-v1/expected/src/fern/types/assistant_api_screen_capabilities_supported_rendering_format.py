

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiScreenCapabilitiesSupportedRenderingFormat(enum.StrEnum):
    """
    The primary supported rendering format for display on the device's screen. This may be used to determine what format of card to be returned when rendering cards.
    """

    UNKNOWN_RENDERING_FORMAT = "UNKNOWN_RENDERING_FORMAT"
    CONCISE_TEXT = "CONCISE_TEXT"
    PROTO_LAYOUT = "PROTO_LAYOUT"
    ELEMENTS = "ELEMENTS"

    def visit(
        self,
        unknown_rendering_format: typing.Callable[[], T_Result],
        concise_text: typing.Callable[[], T_Result],
        proto_layout: typing.Callable[[], T_Result],
        elements: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiScreenCapabilitiesSupportedRenderingFormat.UNKNOWN_RENDERING_FORMAT:
            return unknown_rendering_format()
        if self is AssistantApiScreenCapabilitiesSupportedRenderingFormat.CONCISE_TEXT:
            return concise_text()
        if self is AssistantApiScreenCapabilitiesSupportedRenderingFormat.PROTO_LAYOUT:
            return proto_layout()
        if self is AssistantApiScreenCapabilitiesSupportedRenderingFormat.ELEMENTS:
            return elements()
