

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubmitResponseSimulationResult(enum.StrEnum):
    """
    Resultado de la simulación visual.
    """

    ATTACK_BLOCKED = "attack_blocked"
    ATTACK_SUCCEEDED = "attack_succeeded"

    def visit(
        self, attack_blocked: typing.Callable[[], T_Result], attack_succeeded: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SubmitResponseSimulationResult.ATTACK_BLOCKED:
            return attack_blocked()
        if self is SubmitResponseSimulationResult.ATTACK_SUCCEEDED:
            return attack_succeeded()
