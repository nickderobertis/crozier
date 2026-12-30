

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingSignalAggregatorUrlScoreEligibleExperimentalLayer(enum.StrEnum):
    """
    If this field is set, it indicates the url is eligible to be aggregated to one of the experimental layers.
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
        if self is IndexingSignalAggregatorUrlScoreEligibleExperimentalLayer.PRODUCTION:
            return production()
        if self is IndexingSignalAggregatorUrlScoreEligibleExperimentalLayer.EXPERIMENTAL_LAYER_A:
            return experimental_layer_a()
        if self is IndexingSignalAggregatorUrlScoreEligibleExperimentalLayer.EXPERIMENTAL_LAYER_B:
            return experimental_layer_b()
        if self is IndexingSignalAggregatorUrlScoreEligibleExperimentalLayer.NEXT_LAYER:
            return next_layer()
