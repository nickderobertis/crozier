

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantDevicesPlatformProtoInternalCapabilityStadiaAssistantConfigStadiaPlatform(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    CHROMECAST = "CHROMECAST"
    WEB_BROWSER = "WEB_BROWSER"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        chromecast: typing.Callable[[], T_Result],
        web_browser: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantDevicesPlatformProtoInternalCapabilityStadiaAssistantConfigStadiaPlatform.UNSPECIFIED:
            return unspecified()
        if self is AssistantDevicesPlatformProtoInternalCapabilityStadiaAssistantConfigStadiaPlatform.CHROMECAST:
            return chromecast()
        if self is AssistantDevicesPlatformProtoInternalCapabilityStadiaAssistantConfigStadiaPlatform.WEB_BROWSER:
            return web_browser()
