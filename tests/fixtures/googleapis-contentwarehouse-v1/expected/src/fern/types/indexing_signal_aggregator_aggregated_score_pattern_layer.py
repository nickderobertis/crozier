

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingSignalAggregatorAggregatedScorePatternLayer(enum.StrEnum):
    """
    Experimental layer of the corresponding pattern.
    """

    PRODUCTION = "PRODUCTION"
    EXPERIMENTAL_LAYER_A = "EXPERIMENTAL_LAYER_A"
    EXPERIMENTAL_LAYER_B = "EXPERIMENTAL_LAYER_B"
    NEXT_LAYER = "NEXT_LAYER"

    def visit(
        self,
        production: typing.Callable[[], T_Result],
        experimental_layer_a: typing.Callable[[], T_Result],
        experimental_layer_b: typing.Callable[[], T_Result],
        next_layer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingSignalAggregatorAggregatedScorePatternLayer.PRODUCTION:
            return production()
        if self is IndexingSignalAggregatorAggregatedScorePatternLayer.EXPERIMENTAL_LAYER_A:
            return experimental_layer_a()
        if self is IndexingSignalAggregatorAggregatedScorePatternLayer.EXPERIMENTAL_LAYER_B:
            return experimental_layer_b()
        if self is IndexingSignalAggregatorAggregatedScorePatternLayer.NEXT_LAYER:
            return next_layer()
