

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePhysicalLineProtoMaterialItem(enum.StrEnum):
    UNKNOWN_STRIPE_MATERIAL = "UNKNOWN_STRIPE_MATERIAL"
    PAINT_STRIPE = "PAINT_STRIPE"
    ROUND_DOT = "ROUND_DOT"
    SQUARE_DOT = "SQUARE_DOT"

    def visit(
        self,
        unknown_stripe_material: typing.Callable[[], T_Result],
        paint_stripe: typing.Callable[[], T_Result],
        round_dot: typing.Callable[[], T_Result],
        square_dot: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePhysicalLineProtoMaterialItem.UNKNOWN_STRIPE_MATERIAL:
            return unknown_stripe_material()
        if self is GeostorePhysicalLineProtoMaterialItem.PAINT_STRIPE:
            return paint_stripe()
        if self is GeostorePhysicalLineProtoMaterialItem.ROUND_DOT:
            return round_dot()
        if self is GeostorePhysicalLineProtoMaterialItem.SQUARE_DOT:
            return square_dot()
