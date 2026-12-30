

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1StudyConfigAlgorithm(enum.StrEnum):
    """
    The search algorithm specified for the study.
    """

    ALGORITHM_UNSPECIFIED = "ALGORITHM_UNSPECIFIED"
    GAUSSIAN_PROCESS_BANDIT = "GAUSSIAN_PROCESS_BANDIT"
    GRID_SEARCH = "GRID_SEARCH"
    RANDOM_SEARCH = "RANDOM_SEARCH"

    def visit(
        self,
        algorithm_unspecified: typing.Callable[[], T_Result],
        gaussian_process_bandit: typing.Callable[[], T_Result],
        grid_search: typing.Callable[[], T_Result],
        random_search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1StudyConfigAlgorithm.ALGORITHM_UNSPECIFIED:
            return algorithm_unspecified()
        if self is GoogleCloudMlV1StudyConfigAlgorithm.GAUSSIAN_PROCESS_BANDIT:
            return gaussian_process_bandit()
        if self is GoogleCloudMlV1StudyConfigAlgorithm.GRID_SEARCH:
            return grid_search()
        if self is GoogleCloudMlV1StudyConfigAlgorithm.RANDOM_SEARCH:
            return random_search()
