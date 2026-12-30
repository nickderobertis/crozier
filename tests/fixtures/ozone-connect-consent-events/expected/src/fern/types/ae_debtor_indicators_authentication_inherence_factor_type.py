

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsAuthenticationInherenceFactorType(enum.StrEnum):
    BIOMETRIC = "Biometric"
    FINGERPRINT = "Fingerprint"
    FACE_RECOGNITION = "FaceRecognition"
    IRIS_SCAN = "IrisScan"
    VOICE_RECOGNITION = "VoiceRecognition"
    FIDO_BIOMETRIC = "FIDOBiometric"
    DEVICE_BIOMETRICS = "DeviceBiometrics"
    OTHER = "Other"

    def visit(
        self,
        biometric: typing.Callable[[], T_Result],
        fingerprint: typing.Callable[[], T_Result],
        face_recognition: typing.Callable[[], T_Result],
        iris_scan: typing.Callable[[], T_Result],
        voice_recognition: typing.Callable[[], T_Result],
        fido_biometric: typing.Callable[[], T_Result],
        device_biometrics: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsAuthenticationInherenceFactorType.BIOMETRIC:
            return biometric()
        if self is AeDebtorIndicatorsAuthenticationInherenceFactorType.FINGERPRINT:
            return fingerprint()
        if self is AeDebtorIndicatorsAuthenticationInherenceFactorType.FACE_RECOGNITION:
            return face_recognition()
        if self is AeDebtorIndicatorsAuthenticationInherenceFactorType.IRIS_SCAN:
            return iris_scan()
        if self is AeDebtorIndicatorsAuthenticationInherenceFactorType.VOICE_RECOGNITION:
            return voice_recognition()
        if self is AeDebtorIndicatorsAuthenticationInherenceFactorType.FIDO_BIOMETRIC:
            return fido_biometric()
        if self is AeDebtorIndicatorsAuthenticationInherenceFactorType.DEVICE_BIOMETRICS:
            return device_biometrics()
        if self is AeDebtorIndicatorsAuthenticationInherenceFactorType.OTHER:
            return other()
