

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FrozenSelectionProvenanceSummarySelectionSource(enum.StrEnum):
    TEAM_SELECTION = "team_selection"
    ROLE_OVERRIDE = "role_override"

    def visit(
        self, team_selection: typing.Callable[[], T_Result], role_override: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is FrozenSelectionProvenanceSummarySelectionSource.TEAM_SELECTION:
            return team_selection()
        if self is FrozenSelectionProvenanceSummarySelectionSource.ROLE_OVERRIDE:
            return role_override()
