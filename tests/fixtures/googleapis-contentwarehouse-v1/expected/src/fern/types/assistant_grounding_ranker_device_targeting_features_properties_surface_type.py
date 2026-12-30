

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType(enum.StrEnum):
    """
    Assistant surface type (ontology).
    """

    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    ACCL = "ACCL"
    AGSA = "AGSA"
    ANDROID = "ANDROID"
    ANDROID_AUTO = "ANDROID_AUTO"
    ANDROID_LITE = "ANDROID_LITE"
    ANDROID_PHONE = "ANDROID_PHONE"
    ANDROID_SCREENLESS = "ANDROID_SCREENLESS"
    ANDROID_SMART_DISPLAY = "ANDROID_SMART_DISPLAY"
    ANDROID_TABLET = "ANDROID_TABLET"
    ANDROID_THINGS = "ANDROID_THINGS"
    ANDROID_THINGS_CUBE = "ANDROID_THINGS_CUBE"
    ANDROID_THINGS_JASPER = "ANDROID_THINGS_JASPER"
    ANDROID_TV = "ANDROID_TV"
    ANDROID_WEAR = "ANDROID_WEAR"
    ASSISTANT_KIT = "ASSISTANT_KIT"
    ASSISTANT_SDK = "ASSISTANT_SDK"
    AUTO = "AUTO"
    CAST_OS = "CAST_OS"
    CHROME_OS = "CHROME_OS"
    CHROMECAST_MANHATTAN = "CHROMECAST_MANHATTAN"
    CLOUD_DEVICE = "CLOUD_DEVICE"
    CROS = "CROS"
    FITBIT_OS_WATCH = "FITBIT_OS_WATCH"
    FITBIT_OS_WATCH_ANDROID = "FITBIT_OS_WATCH_ANDROID"
    FITBIT_OS_WATCH_IOS = "FITBIT_OS_WATCH_IOS"
    GOOGLE_HOME = "GOOGLE_HOME"
    HEADPHONE = "HEADPHONE"
    HEADPHONE_ANDROID = "HEADPHONE_ANDROID"
    HEADPHONE_IOS = "HEADPHONE_IOS"
    IOPA = "IOPA"
    IOS = "IOS"
    IOS_SCREENLESS = "IOS_SCREENLESS"
    IPAD = "IPAD"
    IPHONE = "IPHONE"
    KAI_OS = "KAI_OS"
    KAI_OS_AMA = "KAI_OS_AMA"
    LIBASSISTANT = "LIBASSISTANT"
    PHONE = "PHONE"
    PIXEL = "PIXEL"
    PIXEL5 = "PIXEL5"
    PIXEL6 = "PIXEL6"
    PIXEL7 = "PIXEL7"
    PIXEL8 = "PIXEL8"
    PIXEL_BUDS = "PIXEL_BUDS"
    PIXEL_TABLET = "PIXEL_TABLET"
    PIXEL_TABLET_HUB_MODE = "PIXEL_TABLET_HUB_MODE"
    PIXEL_TABLET_PERSONAL_MODE = "PIXEL_TABLET_PERSONAL_MODE"
    PIXEL_WATCH = "PIXEL_WATCH"
    SCREENLESS = "SCREENLESS"
    SMART_DISPLAY = "SMART_DISPLAY"
    SPEAKER = "SPEAKER"
    TABLET = "TABLET"
    TELEPHONE = "TELEPHONE"
    THING = "THING"
    WATCH = "WATCH"
    WEAR_OS = "WEAR_OS"
    WEAR_OS_WATCH = "WEAR_OS_WATCH"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        accl: typing.Callable[[], T_Result],
        agsa: typing.Callable[[], T_Result],
        android: typing.Callable[[], T_Result],
        android_auto: typing.Callable[[], T_Result],
        android_lite: typing.Callable[[], T_Result],
        android_phone: typing.Callable[[], T_Result],
        android_screenless: typing.Callable[[], T_Result],
        android_smart_display: typing.Callable[[], T_Result],
        android_tablet: typing.Callable[[], T_Result],
        android_things: typing.Callable[[], T_Result],
        android_things_cube: typing.Callable[[], T_Result],
        android_things_jasper: typing.Callable[[], T_Result],
        android_tv: typing.Callable[[], T_Result],
        android_wear: typing.Callable[[], T_Result],
        assistant_kit: typing.Callable[[], T_Result],
        assistant_sdk: typing.Callable[[], T_Result],
        auto: typing.Callable[[], T_Result],
        cast_os: typing.Callable[[], T_Result],
        chrome_os: typing.Callable[[], T_Result],
        chromecast_manhattan: typing.Callable[[], T_Result],
        cloud_device: typing.Callable[[], T_Result],
        cros: typing.Callable[[], T_Result],
        fitbit_os_watch: typing.Callable[[], T_Result],
        fitbit_os_watch_android: typing.Callable[[], T_Result],
        fitbit_os_watch_ios: typing.Callable[[], T_Result],
        google_home: typing.Callable[[], T_Result],
        headphone: typing.Callable[[], T_Result],
        headphone_android: typing.Callable[[], T_Result],
        headphone_ios: typing.Callable[[], T_Result],
        iopa: typing.Callable[[], T_Result],
        ios: typing.Callable[[], T_Result],
        ios_screenless: typing.Callable[[], T_Result],
        ipad: typing.Callable[[], T_Result],
        iphone: typing.Callable[[], T_Result],
        kai_os: typing.Callable[[], T_Result],
        kai_os_ama: typing.Callable[[], T_Result],
        libassistant: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        pixel: typing.Callable[[], T_Result],
        pixel5: typing.Callable[[], T_Result],
        pixel6: typing.Callable[[], T_Result],
        pixel7: typing.Callable[[], T_Result],
        pixel8: typing.Callable[[], T_Result],
        pixel_buds: typing.Callable[[], T_Result],
        pixel_tablet: typing.Callable[[], T_Result],
        pixel_tablet_hub_mode: typing.Callable[[], T_Result],
        pixel_tablet_personal_mode: typing.Callable[[], T_Result],
        pixel_watch: typing.Callable[[], T_Result],
        screenless: typing.Callable[[], T_Result],
        smart_display: typing.Callable[[], T_Result],
        speaker: typing.Callable[[], T_Result],
        tablet: typing.Callable[[], T_Result],
        telephone: typing.Callable[[], T_Result],
        thing: typing.Callable[[], T_Result],
        watch: typing.Callable[[], T_Result],
        wear_os: typing.Callable[[], T_Result],
        wear_os_watch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.UNKNOWN_TYPE:
            return unknown_type()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ACCL:
            return accl()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.AGSA:
            return agsa()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID:
            return android()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_AUTO:
            return android_auto()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_LITE:
            return android_lite()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_PHONE:
            return android_phone()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_SCREENLESS:
            return android_screenless()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_SMART_DISPLAY:
            return android_smart_display()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_TABLET:
            return android_tablet()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_THINGS:
            return android_things()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_THINGS_CUBE:
            return android_things_cube()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_THINGS_JASPER:
            return android_things_jasper()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_TV:
            return android_tv()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ANDROID_WEAR:
            return android_wear()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ASSISTANT_KIT:
            return assistant_kit()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.ASSISTANT_SDK:
            return assistant_sdk()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.AUTO:
            return auto()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.CAST_OS:
            return cast_os()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.CHROME_OS:
            return chrome_os()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.CHROMECAST_MANHATTAN:
            return chromecast_manhattan()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.CLOUD_DEVICE:
            return cloud_device()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.CROS:
            return cros()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.FITBIT_OS_WATCH:
            return fitbit_os_watch()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.FITBIT_OS_WATCH_ANDROID:
            return fitbit_os_watch_android()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.FITBIT_OS_WATCH_IOS:
            return fitbit_os_watch_ios()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.GOOGLE_HOME:
            return google_home()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.HEADPHONE:
            return headphone()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.HEADPHONE_ANDROID:
            return headphone_android()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.HEADPHONE_IOS:
            return headphone_ios()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.IOPA:
            return iopa()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.IOS:
            return ios()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.IOS_SCREENLESS:
            return ios_screenless()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.IPAD:
            return ipad()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.IPHONE:
            return iphone()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.KAI_OS:
            return kai_os()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.KAI_OS_AMA:
            return kai_os_ama()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.LIBASSISTANT:
            return libassistant()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PHONE:
            return phone()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL:
            return pixel()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL5:
            return pixel5()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL6:
            return pixel6()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL7:
            return pixel7()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL8:
            return pixel8()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL_BUDS:
            return pixel_buds()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL_TABLET:
            return pixel_tablet()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL_TABLET_HUB_MODE:
            return pixel_tablet_hub_mode()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL_TABLET_PERSONAL_MODE:
            return pixel_tablet_personal_mode()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.PIXEL_WATCH:
            return pixel_watch()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.SCREENLESS:
            return screenless()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.SMART_DISPLAY:
            return smart_display()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.SPEAKER:
            return speaker()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.TABLET:
            return tablet()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.TELEPHONE:
            return telephone()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.THING:
            return thing()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.WATCH:
            return watch()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.WEAR_OS:
            return wear_os()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType.WEAR_OS_WATCH:
            return wear_os_watch()
