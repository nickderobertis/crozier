

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FeatureImportStrategyEnum(enum.StrEnum):
    """
    * `SKIP` - Skip
    * `OVERWRITE_DESTRUCTIVE` - Overwrite Destructive
    """

    SKIP = "SKIP"
    OVERWRITE_DESTRUCTIVE = "OVERWRITE_DESTRUCTIVE"

    def visit(
        self, skip: typing.Callable[[], T_Result], overwrite_destructive: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is FeatureImportStrategyEnum.SKIP:
            return skip()
        if self is FeatureImportStrategyEnum.OVERWRITE_DESTRUCTIVE:
            return overwrite_destructive()
