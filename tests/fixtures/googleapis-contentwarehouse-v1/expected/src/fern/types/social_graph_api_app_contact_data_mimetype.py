

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiAppContactDataMimetype(enum.StrEnum):
    """
    The mimetype of the action defined by the third-party app.
    """

    UNKNOWN_MIMETYPE = "UNKNOWN_MIMETYPE"
    WHATSAPP_PROFILE = "WHATSAPP_PROFILE"
    WHATSAPP_VOIP_CALL = "WHATSAPP_VOIP_CALL"
    WHATSAPP_VIDEO_CALL = "WHATSAPP_VIDEO_CALL"
    LINE_PROFILE = "LINE_PROFILE"
    LINE_VOICE = "LINE_VOICE"
    LINE_VIDEO = "LINE_VIDEO"
    HIKE_MESSAGE = "HIKE_MESSAGE"
    HIKE_MESSAGE_ASSISTANT = "HIKE_MESSAGE_ASSISTANT"
    HIKE_VOICE_CALL = "HIKE_VOICE_CALL"
    HIKE_VIDEO_CALL = "HIKE_VIDEO_CALL"
    TELEGRAM_ANDROID_PROFILE = "TELEGRAM_ANDROID_PROFILE"
    THREEMA_PROFILE = "THREEMA_PROFILE"
    VIBER_OUT_CALL_NONE = "VIBER_OUT_CALL_NONE"
    VIBER_NUMBER_CALL = "VIBER_NUMBER_CALL"
    VIBER_NUMBER_MESSAGE = "VIBER_NUMBER_MESSAGE"
    VIBER_OUT_CALL = "VIBER_OUT_CALL"
    VIBER_GOOGLE_VOICE_MESSAGE = "VIBER_GOOGLE_VOICE_MESSAGE"
    WECHAT_VOICEACTION = "WECHAT_VOICEACTION"
    LINKEDIN_ANDROID_MESSAGING = "LINKEDIN_ANDROID_MESSAGING"
    VK_SENDMSG = "VK_SENDMSG"
    TACHYON_PHONE_AUDIO = "TACHYON_PHONE_AUDIO"
    TACHYON_PHONE = "TACHYON_PHONE"

    def visit(
        self,
        unknown_mimetype: typing.Callable[[], T_Result],
        whatsapp_profile: typing.Callable[[], T_Result],
        whatsapp_voip_call: typing.Callable[[], T_Result],
        whatsapp_video_call: typing.Callable[[], T_Result],
        line_profile: typing.Callable[[], T_Result],
        line_voice: typing.Callable[[], T_Result],
        line_video: typing.Callable[[], T_Result],
        hike_message: typing.Callable[[], T_Result],
        hike_message_assistant: typing.Callable[[], T_Result],
        hike_voice_call: typing.Callable[[], T_Result],
        hike_video_call: typing.Callable[[], T_Result],
        telegram_android_profile: typing.Callable[[], T_Result],
        threema_profile: typing.Callable[[], T_Result],
        viber_out_call_none: typing.Callable[[], T_Result],
        viber_number_call: typing.Callable[[], T_Result],
        viber_number_message: typing.Callable[[], T_Result],
        viber_out_call: typing.Callable[[], T_Result],
        viber_google_voice_message: typing.Callable[[], T_Result],
        wechat_voiceaction: typing.Callable[[], T_Result],
        linkedin_android_messaging: typing.Callable[[], T_Result],
        vk_sendmsg: typing.Callable[[], T_Result],
        tachyon_phone_audio: typing.Callable[[], T_Result],
        tachyon_phone: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiAppContactDataMimetype.UNKNOWN_MIMETYPE:
            return unknown_mimetype()
        if self is SocialGraphApiAppContactDataMimetype.WHATSAPP_PROFILE:
            return whatsapp_profile()
        if self is SocialGraphApiAppContactDataMimetype.WHATSAPP_VOIP_CALL:
            return whatsapp_voip_call()
        if self is SocialGraphApiAppContactDataMimetype.WHATSAPP_VIDEO_CALL:
            return whatsapp_video_call()
        if self is SocialGraphApiAppContactDataMimetype.LINE_PROFILE:
            return line_profile()
        if self is SocialGraphApiAppContactDataMimetype.LINE_VOICE:
            return line_voice()
        if self is SocialGraphApiAppContactDataMimetype.LINE_VIDEO:
            return line_video()
        if self is SocialGraphApiAppContactDataMimetype.HIKE_MESSAGE:
            return hike_message()
        if self is SocialGraphApiAppContactDataMimetype.HIKE_MESSAGE_ASSISTANT:
            return hike_message_assistant()
        if self is SocialGraphApiAppContactDataMimetype.HIKE_VOICE_CALL:
            return hike_voice_call()
        if self is SocialGraphApiAppContactDataMimetype.HIKE_VIDEO_CALL:
            return hike_video_call()
        if self is SocialGraphApiAppContactDataMimetype.TELEGRAM_ANDROID_PROFILE:
            return telegram_android_profile()
        if self is SocialGraphApiAppContactDataMimetype.THREEMA_PROFILE:
            return threema_profile()
        if self is SocialGraphApiAppContactDataMimetype.VIBER_OUT_CALL_NONE:
            return viber_out_call_none()
        if self is SocialGraphApiAppContactDataMimetype.VIBER_NUMBER_CALL:
            return viber_number_call()
        if self is SocialGraphApiAppContactDataMimetype.VIBER_NUMBER_MESSAGE:
            return viber_number_message()
        if self is SocialGraphApiAppContactDataMimetype.VIBER_OUT_CALL:
            return viber_out_call()
        if self is SocialGraphApiAppContactDataMimetype.VIBER_GOOGLE_VOICE_MESSAGE:
            return viber_google_voice_message()
        if self is SocialGraphApiAppContactDataMimetype.WECHAT_VOICEACTION:
            return wechat_voiceaction()
        if self is SocialGraphApiAppContactDataMimetype.LINKEDIN_ANDROID_MESSAGING:
            return linkedin_android_messaging()
        if self is SocialGraphApiAppContactDataMimetype.VK_SENDMSG:
            return vk_sendmsg()
        if self is SocialGraphApiAppContactDataMimetype.TACHYON_PHONE_AUDIO:
            return tachyon_phone_audio()
        if self is SocialGraphApiAppContactDataMimetype.TACHYON_PHONE:
            return tachyon_phone()
