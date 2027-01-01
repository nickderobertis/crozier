

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsGroupElectionOptionHaRole(enum.StrEnum):
    """
    Device HA role
    """

    PRIMARY = "primary"
    SECONDARY = "secondary"

    def visit(self, primary: typing.Callable[[], T_Result], secondary: typing.Callable[[], T_Result]) -> T_Result:
        if self is HaConfigurationsGroupElectionOptionHaRole.PRIMARY:
            return primary()
        if self is HaConfigurationsGroupElectionOptionHaRole.SECONDARY:
            return secondary()
