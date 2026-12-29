

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsAuthenticationPossessionFactorType(enum.StrEnum):
    FIDO2SECURITY_KEY = "FIDO2SecurityKey"
    PASSKEY = "Passkey"
    OTP_DEVICE = "OTPDevice"
    OTP_APP = "OTPApp"
    SMSOTP = "SMSOTP"
    EMAIL_OTP = "EmailOTP"
    PUSH_NOTIFICATION = "PushNotification"
    WEBAUTHN_TOKEN = "WebauthnToken"
    SECURE_ENCLAVE_KEY = "SecureEnclaveKey"
    HARDWARE_OTP_KEY = "HardwareOTPKey"
    TRUSTED_DEVICE = "TrustedDevice"
    OTHER = "Other"

    def visit(
        self,
        fido2security_key: typing.Callable[[], T_Result],
        passkey: typing.Callable[[], T_Result],
        otp_device: typing.Callable[[], T_Result],
        otp_app: typing.Callable[[], T_Result],
        smsotp: typing.Callable[[], T_Result],
        email_otp: typing.Callable[[], T_Result],
        push_notification: typing.Callable[[], T_Result],
        webauthn_token: typing.Callable[[], T_Result],
        secure_enclave_key: typing.Callable[[], T_Result],
        hardware_otp_key: typing.Callable[[], T_Result],
        trusted_device: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.FIDO2SECURITY_KEY:
            return fido2security_key()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.PASSKEY:
            return passkey()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.OTP_DEVICE:
            return otp_device()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.OTP_APP:
            return otp_app()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.SMSOTP:
            return smsotp()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.EMAIL_OTP:
            return email_otp()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.PUSH_NOTIFICATION:
            return push_notification()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.WEBAUTHN_TOKEN:
            return webauthn_token()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.SECURE_ENCLAVE_KEY:
            return secure_enclave_key()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.HARDWARE_OTP_KEY:
            return hardware_otp_key()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.TRUSTED_DEVICE:
            return trusted_device()
        if self is AeDebtorIndicatorsAuthenticationPossessionFactorType.OTHER:
            return other()
