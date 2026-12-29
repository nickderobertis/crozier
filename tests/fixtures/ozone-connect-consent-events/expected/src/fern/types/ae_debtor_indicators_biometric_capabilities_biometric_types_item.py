

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem(enum.StrEnum):
    FINGERPRINT = "Fingerprint"
    FACIAL_RECOGNITION = "FacialRecognition"
    IRIS = "Iris"
    VOICE_PRINT = "VoicePrint"
    OTHER = "Other"

    def visit(
        self,
        fingerprint: typing.Callable[[], T_Result],
        facial_recognition: typing.Callable[[], T_Result],
        iris: typing.Callable[[], T_Result],
        voice_print: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem.FINGERPRINT:
            return fingerprint()
        if self is AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem.FACIAL_RECOGNITION:
            return facial_recognition()
        if self is AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem.IRIS:
            return iris()
        if self is AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem.VOICE_PRINT:
            return voice_print()
        if self is AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem.OTHER:
            return other()
