

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsProtoIndexingCrawlerIdCrawlerIdProtoIndexGrowthExptType(enum.StrEnum):
    """
    Specifies whether the document is a duplicated document from the index growth experiment, detailed at go/indexsize_exp, defaults to not in any experiment.
    """

    INDEX_GROWTH_EXPERIMENT_TYPE_DEFAULT = "INDEX_GROWTH_EXPERIMENT_TYPE_DEFAULT"
    INDEX_GROWTH_EXPERIMENT_TYPE_DUPLICATED = "INDEX_GROWTH_EXPERIMENT_TYPE_DUPLICATED"

    def visit(
        self,
        index_growth_experiment_type_default: typing.Callable[[], T_Result],
        index_growth_experiment_type_duplicated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoIndexGrowthExptType.INDEX_GROWTH_EXPERIMENT_TYPE_DEFAULT:
            return index_growth_experiment_type_default()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoIndexGrowthExptType.INDEX_GROWTH_EXPERIMENT_TYPE_DUPLICATED:
            return index_growth_experiment_type_duplicated()
