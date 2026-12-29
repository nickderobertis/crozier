

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem(enum.StrEnum):
    UNKNOWN_PLATFORM = "UNKNOWN_PLATFORM"
    ANDROID_PLATFORM = "ANDROID_PLATFORM"
    CAST_AUDIO = "CAST_AUDIO"
    CAST_VIDEO = "CAST_VIDEO"
    IOS_PLATFORM = "IOS_PLATFORM"
    DESKTOP_WEB = "DESKTOP_WEB"
    MOBILE_WEB = "MOBILE_WEB"
    CHROMECAST = "CHROMECAST"
    ANDROID_TV = "ANDROID_TV"
    KAIOS_PLATFORM = "KAIOS_PLATFORM"
    MEDIA3P_DEVICE = "MEDIA_3P_DEVICE"

    def visit(
        self,
        unknown_platform: typing.Callable[[], T_Result],
        android_platform: typing.Callable[[], T_Result],
        cast_audio: typing.Callable[[], T_Result],
        cast_video: typing.Callable[[], T_Result],
        ios_platform: typing.Callable[[], T_Result],
        desktop_web: typing.Callable[[], T_Result],
        mobile_web: typing.Callable[[], T_Result],
        chromecast: typing.Callable[[], T_Result],
        android_tv: typing.Callable[[], T_Result],
        kaios_platform: typing.Callable[[], T_Result],
        media3p_device: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.UNKNOWN_PLATFORM:
            return unknown_platform()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.ANDROID_PLATFORM:
            return android_platform()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.CAST_AUDIO:
            return cast_audio()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.CAST_VIDEO:
            return cast_video()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.IOS_PLATFORM:
            return ios_platform()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.DESKTOP_WEB:
            return desktop_web()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.MOBILE_WEB:
            return mobile_web()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.CHROMECAST:
            return chromecast()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.ANDROID_TV:
            return android_tv()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.KAIOS_PLATFORM:
            return kaios_platform()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem.MEDIA3P_DEVICE:
            return media3p_device()
