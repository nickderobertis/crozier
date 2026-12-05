

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualMinorsItem(enum.StrEnum):
    TEXT = "text"

    def visit(self, text: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualMinorsItem.TEXT:
            return text()
