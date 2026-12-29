

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GroupEntityKind(enum.StrEnum):
    """
    The kind of the Group Entity
    """

    CAMPAIGN = "Campaign"
    EXPERIMENT = "Experiment"

    def visit(self, campaign: typing.Callable[[], T_Result], experiment: typing.Callable[[], T_Result]) -> T_Result:
        if self is GroupEntityKind.CAMPAIGN:
            return campaign()
        if self is GroupEntityKind.EXPERIMENT:
            return experiment()
