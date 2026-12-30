

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobTurnToolExecutionMechanismExecutionMechanism(enum.StrEnum):
    LOCAL_DYNAMIC = "local_dynamic"
    PROVIDER_HOSTED = "provider_hosted"

    def visit(
        self, local_dynamic: typing.Callable[[], T_Result], provider_hosted: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is BackgroundAgentJobTurnToolExecutionMechanismExecutionMechanism.LOCAL_DYNAMIC:
            return local_dynamic()
        if self is BackgroundAgentJobTurnToolExecutionMechanismExecutionMechanism.PROVIDER_HOSTED:
            return provider_hosted()
