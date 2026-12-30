

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePredictionStyleImageType(enum.StrEnum):
    """
    Predicted style image type.
    """

    TYPE_UNKNOWN = "TYPE_UNKNOWN"
    TYPE_STAGE = "TYPE_STAGE"
    TYPE_STOCK = "TYPE_STOCK"
    TYPE_STREET = "TYPE_STREET"
    TYPE_OUTFITS = "TYPE_OUTFITS"

    def visit(
        self,
        type_unknown: typing.Callable[[], T_Result],
        type_stage: typing.Callable[[], T_Result],
        type_stock: typing.Callable[[], T_Result],
        type_street: typing.Callable[[], T_Result],
        type_outfits: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePredictionStyleImageType.TYPE_UNKNOWN:
            return type_unknown()
        if self is LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePredictionStyleImageType.TYPE_STAGE:
            return type_stage()
        if self is LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePredictionStyleImageType.TYPE_STOCK:
            return type_stock()
        if self is LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePredictionStyleImageType.TYPE_STREET:
            return type_street()
        if self is LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePredictionStyleImageType.TYPE_OUTFITS:
            return type_outfits()
