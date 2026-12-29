

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettingName(enum.StrEnum):
    """
    The name of the rule setting.
    """

    SSE_DECRYPTION_LOG_INTERNET = "sse.decryption.logInternet"
    SSE_DECRYPTION_LOG_PRIVATE = "sse.decryption.logPrivate"
    SSE_GLOBAL_IPS_ENABLED = "sse.globalIPSEnabled"
    SSE_ZTA_AUTHN_TIMEOUT_ENABLED = "sse.ztaAuthnTimeoutEnabled"
    SSE_TENANT_CONTROL_PROFILE_ID = "sse.tenantControlProfileId"
    SSE_ZTA_AUTHN_TIMEOUT_MINUTES = "sse.ztaAuthnTimeoutMinutes"
    SSE_ZTNA_SESSION_TIMEOUT_MINUTES = "sse.ztnaSessionTimeoutMinutes"
    UMBRELLA_IP_SURROGATES_ENABLED = "umbrella.ipSurrogatesEnabled"
    UMBRELLA_M365COMPATIBILITY = "umbrella.m365Compatibility"
    UMBRELLA_POSTURE_WEB_PROFILE_ID = "umbrella.posture.webProfileId"
    UMBRELLA_POSTURE_IPS_PROFILE_ID = "umbrella.posture.ipsProfileId"
    UMBRELLA_POSTURE_PROFILE_ID_CLIENTBASED = "umbrella.posture.profileIdClientbased"
    UMBRELLA_POSTURE_PROFILE_ID_CLIENTLESS = "umbrella.posture.profileIdClientless"
    UMBRELLA_POSTURE_PRIVATE_SECURITY_PROFILE_ID = "umbrella.posture.privateSecurityProfileId"
    UMBRELLA_LOG_LEVEL = "umbrella.logLevel"
    UMBRELLA_DEFAULT_TRAFFIC = "umbrella.default.traffic"
    GLOBAL_SETTING_DISABLE_DECRYPTION_SOURCE = "global.setting.disableDecryptionSource"

    def visit(
        self,
        sse_decryption_log_internet: typing.Callable[[], T_Result],
        sse_decryption_log_private: typing.Callable[[], T_Result],
        sse_global_ips_enabled: typing.Callable[[], T_Result],
        sse_zta_authn_timeout_enabled: typing.Callable[[], T_Result],
        sse_tenant_control_profile_id: typing.Callable[[], T_Result],
        sse_zta_authn_timeout_minutes: typing.Callable[[], T_Result],
        sse_ztna_session_timeout_minutes: typing.Callable[[], T_Result],
        umbrella_ip_surrogates_enabled: typing.Callable[[], T_Result],
        umbrella_m365compatibility: typing.Callable[[], T_Result],
        umbrella_posture_web_profile_id: typing.Callable[[], T_Result],
        umbrella_posture_ips_profile_id: typing.Callable[[], T_Result],
        umbrella_posture_profile_id_clientbased: typing.Callable[[], T_Result],
        umbrella_posture_profile_id_clientless: typing.Callable[[], T_Result],
        umbrella_posture_private_security_profile_id: typing.Callable[[], T_Result],
        umbrella_log_level: typing.Callable[[], T_Result],
        umbrella_default_traffic: typing.Callable[[], T_Result],
        global_setting_disable_decryption_source: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SettingName.SSE_DECRYPTION_LOG_INTERNET:
            return sse_decryption_log_internet()
        if self is SettingName.SSE_DECRYPTION_LOG_PRIVATE:
            return sse_decryption_log_private()
        if self is SettingName.SSE_GLOBAL_IPS_ENABLED:
            return sse_global_ips_enabled()
        if self is SettingName.SSE_ZTA_AUTHN_TIMEOUT_ENABLED:
            return sse_zta_authn_timeout_enabled()
        if self is SettingName.SSE_TENANT_CONTROL_PROFILE_ID:
            return sse_tenant_control_profile_id()
        if self is SettingName.SSE_ZTA_AUTHN_TIMEOUT_MINUTES:
            return sse_zta_authn_timeout_minutes()
        if self is SettingName.SSE_ZTNA_SESSION_TIMEOUT_MINUTES:
            return sse_ztna_session_timeout_minutes()
        if self is SettingName.UMBRELLA_IP_SURROGATES_ENABLED:
            return umbrella_ip_surrogates_enabled()
        if self is SettingName.UMBRELLA_M365COMPATIBILITY:
            return umbrella_m365compatibility()
        if self is SettingName.UMBRELLA_POSTURE_WEB_PROFILE_ID:
            return umbrella_posture_web_profile_id()
        if self is SettingName.UMBRELLA_POSTURE_IPS_PROFILE_ID:
            return umbrella_posture_ips_profile_id()
        if self is SettingName.UMBRELLA_POSTURE_PROFILE_ID_CLIENTBASED:
            return umbrella_posture_profile_id_clientbased()
        if self is SettingName.UMBRELLA_POSTURE_PROFILE_ID_CLIENTLESS:
            return umbrella_posture_profile_id_clientless()
        if self is SettingName.UMBRELLA_POSTURE_PRIVATE_SECURITY_PROFILE_ID:
            return umbrella_posture_private_security_profile_id()
        if self is SettingName.UMBRELLA_LOG_LEVEL:
            return umbrella_log_level()
        if self is SettingName.UMBRELLA_DEFAULT_TRAFFIC:
            return umbrella_default_traffic()
        if self is SettingName.GLOBAL_SETTING_DISABLE_DECRYPTION_SOURCE:
            return global_setting_disable_decryption_source()
