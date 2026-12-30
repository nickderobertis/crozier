

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersPlexityRequirementSimplePlexity(enum.StrEnum):
    """
    Simple plexity: the slot's filler must allow the specified plexity value, for example it must contain multiple individuals if the plexity is MULTIPLEX.
    """

    UNSPECIFIED_PLEXITY = "UNSPECIFIED_PLEXITY"
    UNIPLEX = "UNIPLEX"
    MULTIPLEX = "MULTIPLEX"
    ANY_PLEXITY = "ANY_PLEXITY"

    def visit(
        self,
        unspecified_plexity: typing.Callable[[], T_Result],
        uniplex: typing.Callable[[], T_Result],
        multiplex: typing.Callable[[], T_Result],
        any_plexity: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersPlexityRequirementSimplePlexity.UNSPECIFIED_PLEXITY:
            return unspecified_plexity()
        if self is KnowledgeAnswersPlexityRequirementSimplePlexity.UNIPLEX:
            return uniplex()
        if self is KnowledgeAnswersPlexityRequirementSimplePlexity.MULTIPLEX:
            return multiplex()
        if self is KnowledgeAnswersPlexityRequirementSimplePlexity.ANY_PLEXITY:
            return any_plexity()
