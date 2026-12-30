

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreBuildingProtoStructure(enum.StrEnum):
    """
    "Structure" denotes a physical architecture of the building that is readily visible. This attribute is useful in that rarer structures can make good landmarks.
    """

    STRUCTURE_ANY = "STRUCTURE_ANY"
    STRUCTURE_TOWER = "STRUCTURE_TOWER"
    STRUCTURE_DOME = "STRUCTURE_DOME"
    STRUCTURE_CASTLE = "STRUCTURE_CASTLE"
    STRUCTURE_SHRINE = "STRUCTURE_SHRINE"
    STRUCTURE_TEMPLE = "STRUCTURE_TEMPLE"
    STRUCTURE_TANK = "STRUCTURE_TANK"

    def visit(
        self,
        structure_any: typing.Callable[[], T_Result],
        structure_tower: typing.Callable[[], T_Result],
        structure_dome: typing.Callable[[], T_Result],
        structure_castle: typing.Callable[[], T_Result],
        structure_shrine: typing.Callable[[], T_Result],
        structure_temple: typing.Callable[[], T_Result],
        structure_tank: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreBuildingProtoStructure.STRUCTURE_ANY:
            return structure_any()
        if self is GeostoreBuildingProtoStructure.STRUCTURE_TOWER:
            return structure_tower()
        if self is GeostoreBuildingProtoStructure.STRUCTURE_DOME:
            return structure_dome()
        if self is GeostoreBuildingProtoStructure.STRUCTURE_CASTLE:
            return structure_castle()
        if self is GeostoreBuildingProtoStructure.STRUCTURE_SHRINE:
            return structure_shrine()
        if self is GeostoreBuildingProtoStructure.STRUCTURE_TEMPLE:
            return structure_temple()
        if self is GeostoreBuildingProtoStructure.STRUCTURE_TANK:
            return structure_tank()
