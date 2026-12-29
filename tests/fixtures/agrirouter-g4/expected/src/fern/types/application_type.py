

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApplicationType(enum.StrEnum):
    """
    Catalog type of an application. It determines how the application is
    connected: a `COMMUNICATION_UNIT` is onboarded with a registration
    code entered on the machine, every other type via its own deep URL.
    """

    COMMUNICATION_UNIT = "COMMUNICATION_UNIT"
    FARMING_SOFTWARE = "FARMING_SOFTWARE"
    TELEMETRY_PLATFORM = "TELEMETRY_PLATFORM"
    G4APPLICATION = "G4_APPLICATION"

    def visit(
        self,
        communication_unit: typing.Callable[[], T_Result],
        farming_software: typing.Callable[[], T_Result],
        telemetry_platform: typing.Callable[[], T_Result],
        g4application: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ApplicationType.COMMUNICATION_UNIT:
            return communication_unit()
        if self is ApplicationType.FARMING_SOFTWARE:
            return farming_software()
        if self is ApplicationType.TELEMETRY_PLATFORM:
            return telemetry_platform()
        if self is ApplicationType.G4APPLICATION:
            return g4application()
