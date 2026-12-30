

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreBarrierLogicalMaterialProtoMaterialItem(enum.StrEnum):
    UNKNOWN_LOGICAL_MATERIAL = "UNKNOWN_LOGICAL_MATERIAL"
    CONCRETE = "CONCRETE"
    METAL = "METAL"
    PLASTIC = "PLASTIC"
    STONE = "STONE"
    TIMBER = "TIMBER"

    def visit(
        self,
        unknown_logical_material: typing.Callable[[], T_Result],
        concrete: typing.Callable[[], T_Result],
        metal: typing.Callable[[], T_Result],
        plastic: typing.Callable[[], T_Result],
        stone: typing.Callable[[], T_Result],
        timber: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreBarrierLogicalMaterialProtoMaterialItem.UNKNOWN_LOGICAL_MATERIAL:
            return unknown_logical_material()
        if self is GeostoreBarrierLogicalMaterialProtoMaterialItem.CONCRETE:
            return concrete()
        if self is GeostoreBarrierLogicalMaterialProtoMaterialItem.METAL:
            return metal()
        if self is GeostoreBarrierLogicalMaterialProtoMaterialItem.PLASTIC:
            return plastic()
        if self is GeostoreBarrierLogicalMaterialProtoMaterialItem.STONE:
            return stone()
        if self is GeostoreBarrierLogicalMaterialProtoMaterialItem.TIMBER:
            return timber()
