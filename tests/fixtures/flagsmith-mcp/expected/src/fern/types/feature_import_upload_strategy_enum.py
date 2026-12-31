

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FeatureImportUploadStrategyEnum(enum.StrEnum):
    """
    * `SKIP` - SKIP
    * `OVERWRITE_DESTRUCTIVE` - OVERWRITE_DESTRUCTIVE
    """

    SKIP = "SKIP"
    OVERWRITE_DESTRUCTIVE = "OVERWRITE_DESTRUCTIVE"

    def visit(
        self, skip: typing.Callable[[], T_Result], overwrite_destructive: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is FeatureImportUploadStrategyEnum.SKIP:
            return skip()
        if self is FeatureImportUploadStrategyEnum.OVERWRITE_DESTRUCTIVE:
            return overwrite_destructive()
