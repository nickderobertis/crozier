

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesSurfaceTypeType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    ANDROID_ALLO = "ANDROID_ALLO"
    ANDROID_AUTO = "ANDROID_AUTO"
    ANDROID_THINGS_CUBE = "ANDROID_THINGS_CUBE"
    ANDROID_THINGS_JASPER = "ANDROID_THINGS_JASPER"
    ANDROID_TV = "ANDROID_TV"
    ANDROID_TV_KIDS = "ANDROID_TV_KIDS"
    ANDROID_WEAR = "ANDROID_WEAR"
    AR_GLASSES = "AR_GLASSES"
    ASSISTANT_SDK = "ASSISTANT_SDK"
    AUDIOWEAR = "AUDIOWEAR"
    BUBBLE_CHARACTERS_IOS = "BUBBLE_CHARACTERS_IOS"
    CAPABILITY_BASED_SURFACE = "CAPABILITY_BASED_SURFACE"
    CHROMECAST_ASSISTANT = "CHROMECAST_ASSISTANT"
    CHROMECAST_MANHATTAN = "CHROMECAST_MANHATTAN"
    CHROMECAST_SEARCH = "CHROMECAST_SEARCH"
    CLOUD_DEVICE = "CLOUD_DEVICE"
    COMPANION_SCREEN = "COMPANION_SCREEN"
    DYNAMITE_WEB = "DYNAMITE_WEB"
    ENSEMBLE = "ENSEMBLE"
    EYESFREE_AGSA = "EYESFREE_AGSA"
    EYESFREE_GMM = "EYESFREE_GMM"
    GBOARD = "GBOARD"
    GLASS = "GLASS"
    GOOGLE_HOME = "GOOGLE_HOME"
    HANGOUTS_CHATBOT = "HANGOUTS_CHATBOT"
    IOS_ALLO = "IOS_ALLO"
    IOS_GSA = "IOS_GSA"
    IOS_WEAR = "IOS_WEAR"
    LIBASSISTANT = "LIBASSISTANT"
    LINE_CHATBOT = "LINE_CHATBOT"
    MULTIMODAL_AGSA = "MULTIMODAL_AGSA"
    NON_ASSISTANT_SURFACE = "NON_ASSISTANT_SURFACE"
    OPA_AGSA = "OPA_AGSA"
    OPA_AGSA_CHROME_OS = "OPA_AGSA_CHROME_OS"
    OPA_ANDROID_AUTO = "OPA_ANDROID_AUTO"
    OPA_ANDROID_LITE = "OPA_ANDROID_LITE"
    OPA_ANDROID_SCREENLESS = "OPA_ANDROID_SCREENLESS"
    OPA_ANDROID_SMART_DISPLAY = "OPA_ANDROID_SMART_DISPLAY"
    OPA_ANDROID_TABLET = "OPA_ANDROID_TABLET"
    OPA_CROS = "OPA_CROS"
    OPA_GACS = "OPA_GACS"
    OPA_IOS = "OPA_IOS"
    OPA_IOS_SCREENLESS = "OPA_IOS_SCREENLESS"
    OPA_KAIOS = "OPA_KAIOS"
    OPA_MOBILE_WEB = "OPA_MOBILE_WEB"
    RTOS_PHONE = "RTOS_PHONE"
    SMS_CHATBOT = "SMS_CHATBOT"
    TELEGRAM_CHATBOT = "TELEGRAM_CHATBOT"
    TELEPHONE_ASSISTANT = "TELEPHONE_ASSISTANT"
    VERILY_ONDUO = "VERILY_ONDUO"
    YOUTUBE_APP = "YOUTUBE_APP"
    AGSA_BISTO_FOR_EVAL = "AGSA_BISTO_FOR_EVAL"
    COGSWORTH_FOR_EVAL = "COGSWORTH_FOR_EVAL"
    LOCKHART_MIC_FOR_EVAL = "LOCKHART_MIC_FOR_EVAL"
    OPA_ANDROID_AUTO_EMBEDDED_FAKE = "OPA_ANDROID_AUTO_EMBEDDED_FAKE"
    SPARK = "SPARK"
    WALLE = "WALLE"
    UNIT_TESTING = "UNIT_TESTING"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        android_allo: typing.Callable[[], T_Result],
        android_auto: typing.Callable[[], T_Result],
        android_things_cube: typing.Callable[[], T_Result],
        android_things_jasper: typing.Callable[[], T_Result],
        android_tv: typing.Callable[[], T_Result],
        android_tv_kids: typing.Callable[[], T_Result],
        android_wear: typing.Callable[[], T_Result],
        ar_glasses: typing.Callable[[], T_Result],
        assistant_sdk: typing.Callable[[], T_Result],
        audiowear: typing.Callable[[], T_Result],
        bubble_characters_ios: typing.Callable[[], T_Result],
        capability_based_surface: typing.Callable[[], T_Result],
        chromecast_assistant: typing.Callable[[], T_Result],
        chromecast_manhattan: typing.Callable[[], T_Result],
        chromecast_search: typing.Callable[[], T_Result],
        cloud_device: typing.Callable[[], T_Result],
        companion_screen: typing.Callable[[], T_Result],
        dynamite_web: typing.Callable[[], T_Result],
        ensemble: typing.Callable[[], T_Result],
        eyesfree_agsa: typing.Callable[[], T_Result],
        eyesfree_gmm: typing.Callable[[], T_Result],
        gboard: typing.Callable[[], T_Result],
        glass: typing.Callable[[], T_Result],
        google_home: typing.Callable[[], T_Result],
        hangouts_chatbot: typing.Callable[[], T_Result],
        ios_allo: typing.Callable[[], T_Result],
        ios_gsa: typing.Callable[[], T_Result],
        ios_wear: typing.Callable[[], T_Result],
        libassistant: typing.Callable[[], T_Result],
        line_chatbot: typing.Callable[[], T_Result],
        multimodal_agsa: typing.Callable[[], T_Result],
        non_assistant_surface: typing.Callable[[], T_Result],
        opa_agsa: typing.Callable[[], T_Result],
        opa_agsa_chrome_os: typing.Callable[[], T_Result],
        opa_android_auto: typing.Callable[[], T_Result],
        opa_android_lite: typing.Callable[[], T_Result],
        opa_android_screenless: typing.Callable[[], T_Result],
        opa_android_smart_display: typing.Callable[[], T_Result],
        opa_android_tablet: typing.Callable[[], T_Result],
        opa_cros: typing.Callable[[], T_Result],
        opa_gacs: typing.Callable[[], T_Result],
        opa_ios: typing.Callable[[], T_Result],
        opa_ios_screenless: typing.Callable[[], T_Result],
        opa_kaios: typing.Callable[[], T_Result],
        opa_mobile_web: typing.Callable[[], T_Result],
        rtos_phone: typing.Callable[[], T_Result],
        sms_chatbot: typing.Callable[[], T_Result],
        telegram_chatbot: typing.Callable[[], T_Result],
        telephone_assistant: typing.Callable[[], T_Result],
        verily_onduo: typing.Callable[[], T_Result],
        youtube_app: typing.Callable[[], T_Result],
        agsa_bisto_for_eval: typing.Callable[[], T_Result],
        cogsworth_for_eval: typing.Callable[[], T_Result],
        lockhart_mic_for_eval: typing.Callable[[], T_Result],
        opa_android_auto_embedded_fake: typing.Callable[[], T_Result],
        spark: typing.Callable[[], T_Result],
        walle: typing.Callable[[], T_Result],
        unit_testing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesSurfaceTypeType.UNKNOWN:
            return unknown()
        if self is AssistantApiCoreTypesSurfaceTypeType.ANDROID_ALLO:
            return android_allo()
        if self is AssistantApiCoreTypesSurfaceTypeType.ANDROID_AUTO:
            return android_auto()
        if self is AssistantApiCoreTypesSurfaceTypeType.ANDROID_THINGS_CUBE:
            return android_things_cube()
        if self is AssistantApiCoreTypesSurfaceTypeType.ANDROID_THINGS_JASPER:
            return android_things_jasper()
        if self is AssistantApiCoreTypesSurfaceTypeType.ANDROID_TV:
            return android_tv()
        if self is AssistantApiCoreTypesSurfaceTypeType.ANDROID_TV_KIDS:
            return android_tv_kids()
        if self is AssistantApiCoreTypesSurfaceTypeType.ANDROID_WEAR:
            return android_wear()
        if self is AssistantApiCoreTypesSurfaceTypeType.AR_GLASSES:
            return ar_glasses()
        if self is AssistantApiCoreTypesSurfaceTypeType.ASSISTANT_SDK:
            return assistant_sdk()
        if self is AssistantApiCoreTypesSurfaceTypeType.AUDIOWEAR:
            return audiowear()
        if self is AssistantApiCoreTypesSurfaceTypeType.BUBBLE_CHARACTERS_IOS:
            return bubble_characters_ios()
        if self is AssistantApiCoreTypesSurfaceTypeType.CAPABILITY_BASED_SURFACE:
            return capability_based_surface()
        if self is AssistantApiCoreTypesSurfaceTypeType.CHROMECAST_ASSISTANT:
            return chromecast_assistant()
        if self is AssistantApiCoreTypesSurfaceTypeType.CHROMECAST_MANHATTAN:
            return chromecast_manhattan()
        if self is AssistantApiCoreTypesSurfaceTypeType.CHROMECAST_SEARCH:
            return chromecast_search()
        if self is AssistantApiCoreTypesSurfaceTypeType.CLOUD_DEVICE:
            return cloud_device()
        if self is AssistantApiCoreTypesSurfaceTypeType.COMPANION_SCREEN:
            return companion_screen()
        if self is AssistantApiCoreTypesSurfaceTypeType.DYNAMITE_WEB:
            return dynamite_web()
        if self is AssistantApiCoreTypesSurfaceTypeType.ENSEMBLE:
            return ensemble()
        if self is AssistantApiCoreTypesSurfaceTypeType.EYESFREE_AGSA:
            return eyesfree_agsa()
        if self is AssistantApiCoreTypesSurfaceTypeType.EYESFREE_GMM:
            return eyesfree_gmm()
        if self is AssistantApiCoreTypesSurfaceTypeType.GBOARD:
            return gboard()
        if self is AssistantApiCoreTypesSurfaceTypeType.GLASS:
            return glass()
        if self is AssistantApiCoreTypesSurfaceTypeType.GOOGLE_HOME:
            return google_home()
        if self is AssistantApiCoreTypesSurfaceTypeType.HANGOUTS_CHATBOT:
            return hangouts_chatbot()
        if self is AssistantApiCoreTypesSurfaceTypeType.IOS_ALLO:
            return ios_allo()
        if self is AssistantApiCoreTypesSurfaceTypeType.IOS_GSA:
            return ios_gsa()
        if self is AssistantApiCoreTypesSurfaceTypeType.IOS_WEAR:
            return ios_wear()
        if self is AssistantApiCoreTypesSurfaceTypeType.LIBASSISTANT:
            return libassistant()
        if self is AssistantApiCoreTypesSurfaceTypeType.LINE_CHATBOT:
            return line_chatbot()
        if self is AssistantApiCoreTypesSurfaceTypeType.MULTIMODAL_AGSA:
            return multimodal_agsa()
        if self is AssistantApiCoreTypesSurfaceTypeType.NON_ASSISTANT_SURFACE:
            return non_assistant_surface()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_AGSA:
            return opa_agsa()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_AGSA_CHROME_OS:
            return opa_agsa_chrome_os()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_ANDROID_AUTO:
            return opa_android_auto()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_ANDROID_LITE:
            return opa_android_lite()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_ANDROID_SCREENLESS:
            return opa_android_screenless()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_ANDROID_SMART_DISPLAY:
            return opa_android_smart_display()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_ANDROID_TABLET:
            return opa_android_tablet()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_CROS:
            return opa_cros()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_GACS:
            return opa_gacs()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_IOS:
            return opa_ios()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_IOS_SCREENLESS:
            return opa_ios_screenless()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_KAIOS:
            return opa_kaios()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_MOBILE_WEB:
            return opa_mobile_web()
        if self is AssistantApiCoreTypesSurfaceTypeType.RTOS_PHONE:
            return rtos_phone()
        if self is AssistantApiCoreTypesSurfaceTypeType.SMS_CHATBOT:
            return sms_chatbot()
        if self is AssistantApiCoreTypesSurfaceTypeType.TELEGRAM_CHATBOT:
            return telegram_chatbot()
        if self is AssistantApiCoreTypesSurfaceTypeType.TELEPHONE_ASSISTANT:
            return telephone_assistant()
        if self is AssistantApiCoreTypesSurfaceTypeType.VERILY_ONDUO:
            return verily_onduo()
        if self is AssistantApiCoreTypesSurfaceTypeType.YOUTUBE_APP:
            return youtube_app()
        if self is AssistantApiCoreTypesSurfaceTypeType.AGSA_BISTO_FOR_EVAL:
            return agsa_bisto_for_eval()
        if self is AssistantApiCoreTypesSurfaceTypeType.COGSWORTH_FOR_EVAL:
            return cogsworth_for_eval()
        if self is AssistantApiCoreTypesSurfaceTypeType.LOCKHART_MIC_FOR_EVAL:
            return lockhart_mic_for_eval()
        if self is AssistantApiCoreTypesSurfaceTypeType.OPA_ANDROID_AUTO_EMBEDDED_FAKE:
            return opa_android_auto_embedded_fake()
        if self is AssistantApiCoreTypesSurfaceTypeType.SPARK:
            return spark()
        if self is AssistantApiCoreTypesSurfaceTypeType.WALLE:
            return walle()
        if self is AssistantApiCoreTypesSurfaceTypeType.UNIT_TESTING:
            return unit_testing()
