

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualItem(enum.StrEnum):
    TEXT = "text"
    IMAGE = "image"

    def visit(self, text: typing.Callable[[], T_Result], image: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualItem.TEXT:
            return text()
        if self is CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualItem.IMAGE:
            return image()
