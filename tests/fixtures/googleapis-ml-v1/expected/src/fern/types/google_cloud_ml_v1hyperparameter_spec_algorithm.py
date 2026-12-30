

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1HyperparameterSpecAlgorithm(enum.StrEnum):
    """
    Optional. The search algorithm specified for the hyperparameter tuning job. Uses the default AI Platform hyperparameter tuning algorithm if unspecified.
    """

    ALGORITHM_UNSPECIFIED = "ALGORITHM_UNSPECIFIED"
    GRID_SEARCH = "GRID_SEARCH"
    RANDOM_SEARCH = "RANDOM_SEARCH"

    def visit(
        self,
        algorithm_unspecified: typing.Callable[[], T_Result],
        grid_search: typing.Callable[[], T_Result],
        random_search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1HyperparameterSpecAlgorithm.ALGORITHM_UNSPECIFIED:
            return algorithm_unspecified()
        if self is GoogleCloudMlV1HyperparameterSpecAlgorithm.GRID_SEARCH:
            return grid_search()
        if self is GoogleCloudMlV1HyperparameterSpecAlgorithm.RANDOM_SEARCH:
            return random_search()
