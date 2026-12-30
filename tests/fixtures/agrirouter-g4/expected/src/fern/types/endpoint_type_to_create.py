

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EndpointTypeToCreate(enum.StrEnum):
    """
    Type of an endpoint that can be created via this G4 API. Legacy types
    such as `communication_unit` and `telemetry_platform` cannot be
    created here; see `EndpointType` for the full set that may be observed.

    `farming_software` is accepted as a deprecated alias for
    `cloud_software` and will be removed in a future revision.
    """

    CLOUD_SOFTWARE = "cloud_software"
    VIRTUAL_COMMUNICATION_UNIT = "virtual_communication_unit"
    FARMING_SOFTWARE = "farming_software"

    def visit(
        self,
        cloud_software: typing.Callable[[], T_Result],
        virtual_communication_unit: typing.Callable[[], T_Result],
        farming_software: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EndpointTypeToCreate.CLOUD_SOFTWARE:
            return cloud_software()
        if self is EndpointTypeToCreate.VIRTUAL_COMMUNICATION_UNIT:
            return virtual_communication_unit()
        if self is EndpointTypeToCreate.FARMING_SOFTWARE:
            return farming_software()
