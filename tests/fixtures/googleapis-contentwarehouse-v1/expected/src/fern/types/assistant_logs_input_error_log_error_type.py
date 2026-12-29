

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsInputErrorLogErrorType(enum.StrEnum):
    ERROR_UNKNOWN = "ERROR_UNKNOWN"
    ERROR_DEVICE_PROPERTIES = "ERROR_DEVICE_PROPERTIES"
    ERROR_HOME_GRAPH = "ERROR_HOME_GRAPH"
    ERROR_CAPABILITIES_ACROSS_DEVICES = "ERROR_CAPABILITIES_ACROSS_DEVICES"
    ERROR_SURFACE_IDENTITIES_ACROSS_DEVICES = "ERROR_SURFACE_IDENTITIES_ACROSS_DEVICES"

    def visit(
        self,
        error_unknown: typing.Callable[[], T_Result],
        error_device_properties: typing.Callable[[], T_Result],
        error_home_graph: typing.Callable[[], T_Result],
        error_capabilities_across_devices: typing.Callable[[], T_Result],
        error_surface_identities_across_devices: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsInputErrorLogErrorType.ERROR_UNKNOWN:
            return error_unknown()
        if self is AssistantLogsInputErrorLogErrorType.ERROR_DEVICE_PROPERTIES:
            return error_device_properties()
        if self is AssistantLogsInputErrorLogErrorType.ERROR_HOME_GRAPH:
            return error_home_graph()
        if self is AssistantLogsInputErrorLogErrorType.ERROR_CAPABILITIES_ACROSS_DEVICES:
            return error_capabilities_across_devices()
        if self is AssistantLogsInputErrorLogErrorType.ERROR_SURFACE_IDENTITIES_ACROSS_DEVICES:
            return error_surface_identities_across_devices()
