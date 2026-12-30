

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiProactiveOutputHealthAndFitnessProactive(enum.StrEnum):
    """
    Allows displaying Health and Fitness content on proactive surfaces. This is a sub bit of the device-wide PR bit - the device-wide PR bit must be enabled AND this vertical sub bit must be enabled for H&F content to be shown. This bit will be available on all surfaces that have the proactive-bit enabled. If the proactive-bit is not enabled, then we do not show health and fitness content at all (or even allow access to this setting).
    """

    NO_HEALTH_AND_FITNESS_PROACTIVE_OUTPUT = "NO_HEALTH_AND_FITNESS_PROACTIVE_OUTPUT"
    ALL_HEALTH_AND_FITNESS_PROACTIVE_OUTPUT = "ALL_HEALTH_AND_FITNESS_PROACTIVE_OUTPUT"

    def visit(
        self,
        no_health_and_fitness_proactive_output: typing.Callable[[], T_Result],
        all_health_and_fitness_proactive_output: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiProactiveOutputHealthAndFitnessProactive.NO_HEALTH_AND_FITNESS_PROACTIVE_OUTPUT:
            return no_health_and_fitness_proactive_output()
        if self is AssistantApiProactiveOutputHealthAndFitnessProactive.ALL_HEALTH_AND_FITNESS_PROACTIVE_OUTPUT:
            return all_health_and_fitness_proactive_output()
