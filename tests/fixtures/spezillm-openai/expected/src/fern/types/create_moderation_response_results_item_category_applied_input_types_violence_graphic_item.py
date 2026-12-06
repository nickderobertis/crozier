

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceGraphicItem(enum.StrEnum):
    TEXT = "text"
    IMAGE = "image"

    def visit(self, text: typing.Callable[[], T_Result], image: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceGraphicItem.TEXT:
            return text()
        if self is CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceGraphicItem.IMAGE:
            return image()
