

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantRole(enum.StrEnum):
    """
    Network role in the exchange
    """

    DESIGN_PROVIDER = "DESIGN_PROVIDER"
    LAB_PROVIDER = "LAB_PROVIDER"

    def visit(
        self, design_provider: typing.Callable[[], T_Result], lab_provider: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ParticipantRole.DESIGN_PROVIDER:
            return design_provider()
        if self is ParticipantRole.LAB_PROVIDER:
            return lab_provider()
