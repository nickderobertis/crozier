

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtcJobErrorCodeName(enum.StrEnum):
    ERROR_UNKNOWN_FAILURE = "ErrorUnknownFailure"
    ERROR_TIMEOUT = "ErrorTimeout"
    ERROR_NOT_ENOUGH_MEMORY = "ErrorNotEnoughMemory"
    ERROR_NON_ZERO_CONTAINER_EXIT_CODE = "ErrorNonZeroContainerExitCode"
    ERROR_COST_EXCEEDED = "ErrorCostExceeded"
    ERROR_INFRASTRUCTURE_FAULT = "ErrorInfrastructureFault"
    ERROR_INSTANCE_TERMINATION = "ErrorInstanceTermination"
    ERROR_STARTING_CONTAINER = "ErrorStartingContainer"
    ERROR_PROVIDER_DOWN = "ErrorProviderDown"
    ERROR_PROVIDER_REGION_DOWN = "ErrorProviderRegionDown"

    def visit(
        self,
        error_unknown_failure: typing.Callable[[], T_Result],
        error_timeout: typing.Callable[[], T_Result],
        error_not_enough_memory: typing.Callable[[], T_Result],
        error_non_zero_container_exit_code: typing.Callable[[], T_Result],
        error_cost_exceeded: typing.Callable[[], T_Result],
        error_infrastructure_fault: typing.Callable[[], T_Result],
        error_instance_termination: typing.Callable[[], T_Result],
        error_starting_container: typing.Callable[[], T_Result],
        error_provider_down: typing.Callable[[], T_Result],
        error_provider_region_down: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtcJobErrorCodeName.ERROR_UNKNOWN_FAILURE:
            return error_unknown_failure()
        if self is HtcJobErrorCodeName.ERROR_TIMEOUT:
            return error_timeout()
        if self is HtcJobErrorCodeName.ERROR_NOT_ENOUGH_MEMORY:
            return error_not_enough_memory()
        if self is HtcJobErrorCodeName.ERROR_NON_ZERO_CONTAINER_EXIT_CODE:
            return error_non_zero_container_exit_code()
        if self is HtcJobErrorCodeName.ERROR_COST_EXCEEDED:
            return error_cost_exceeded()
        if self is HtcJobErrorCodeName.ERROR_INFRASTRUCTURE_FAULT:
            return error_infrastructure_fault()
        if self is HtcJobErrorCodeName.ERROR_INSTANCE_TERMINATION:
            return error_instance_termination()
        if self is HtcJobErrorCodeName.ERROR_STARTING_CONTAINER:
            return error_starting_container()
        if self is HtcJobErrorCodeName.ERROR_PROVIDER_DOWN:
            return error_provider_down()
        if self is HtcJobErrorCodeName.ERROR_PROVIDER_REGION_DOWN:
            return error_provider_region_down()
