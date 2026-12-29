

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsDeviceInformationDeviceEnvironmentContextItem(enum.StrEnum):
    VPN_DETECTED = "VPNDetected"
    EMULATOR_DETECTED = "EmulatorDetected"

    def visit(
        self, vpn_detected: typing.Callable[[], T_Result], emulator_detected: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AeDebtorIndicatorsDeviceInformationDeviceEnvironmentContextItem.VPN_DETECTED:
            return vpn_detected()
        if self is AeDebtorIndicatorsDeviceInformationDeviceEnvironmentContextItem.EMULATOR_DETECTED:
            return emulator_detected()
