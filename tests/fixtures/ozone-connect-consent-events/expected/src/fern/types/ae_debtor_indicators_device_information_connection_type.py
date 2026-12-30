

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsDeviceInformationConnectionType(enum.StrEnum):
    """
    Type of connection to the internet
    """

    WI_FI = "WiFi"
    CELLULAR = "Cellular"
    OTHER = "Other"

    def visit(
        self,
        wi_fi: typing.Callable[[], T_Result],
        cellular: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsDeviceInformationConnectionType.WI_FI:
            return wi_fi()
        if self is AeDebtorIndicatorsDeviceInformationConnectionType.CELLULAR:
            return cellular()
        if self is AeDebtorIndicatorsDeviceInformationConnectionType.OTHER:
            return other()
