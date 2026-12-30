

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EndpointType(enum.StrEnum):
    """
    Type of an endpoint that can be observed in the system. This includes
    types that can be created via this G4 API as well as legacy types that
    can only be created via the G2/G3 APIs. For values accepted when
    creating an endpoint, see `EndpointTypeToCreate`.
    """

    CLOUD_SOFTWARE = "cloud_software"
    VIRTUAL_COMMUNICATION_UNIT = "virtual_communication_unit"
    COMMUNICATION_UNIT = "communication_unit"
    TELEMETRY_PLATFORM = "telemetry_platform"

    def visit(
        self,
        cloud_software: typing.Callable[[], T_Result],
        virtual_communication_unit: typing.Callable[[], T_Result],
        communication_unit: typing.Callable[[], T_Result],
        telemetry_platform: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EndpointType.CLOUD_SOFTWARE:
            return cloud_software()
        if self is EndpointType.VIRTUAL_COMMUNICATION_UNIT:
            return virtual_communication_unit()
        if self is EndpointType.COMMUNICATION_UNIT:
            return communication_unit()
        if self is EndpointType.TELEMETRY_PLATFORM:
            return telemetry_platform()
