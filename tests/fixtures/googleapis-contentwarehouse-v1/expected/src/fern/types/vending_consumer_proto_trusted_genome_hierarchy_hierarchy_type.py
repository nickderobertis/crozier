

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VendingConsumerProtoTrustedGenomeHierarchyHierarchyType(enum.StrEnum):
    """
    The (hierarchy-level) type of this Trusted Genome hierarchy. Will only be populated when meeting certain criteria, e.g. 'GD2_Game_Main' means this hierarchy of entities can serve as the main game genre for Game Discovery 2.0.
    """

    UNKNOWN_HIERARCHY_TYPE = "UNKNOWN_HIERARCHY_TYPE"
    GD2GAME_MAIN = "GD2_GAME_MAIN"
    GD2GAME_SUB = "GD2_GAME_SUB"

    def visit(
        self,
        unknown_hierarchy_type: typing.Callable[[], T_Result],
        gd2game_main: typing.Callable[[], T_Result],
        gd2game_sub: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VendingConsumerProtoTrustedGenomeHierarchyHierarchyType.UNKNOWN_HIERARCHY_TYPE:
            return unknown_hierarchy_type()
        if self is VendingConsumerProtoTrustedGenomeHierarchyHierarchyType.GD2GAME_MAIN:
            return gd2game_main()
        if self is VendingConsumerProtoTrustedGenomeHierarchyHierarchyType.GD2GAME_SUB:
            return gd2game_sub()
