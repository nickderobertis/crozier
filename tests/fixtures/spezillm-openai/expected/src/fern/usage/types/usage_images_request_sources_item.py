

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UsageImagesRequestSourcesItem(enum.StrEnum):
    IMAGE_GENERATION = "image.generation"
    IMAGE_EDIT = "image.edit"
    IMAGE_VARIATION = "image.variation"

    def visit(
        self,
        image_generation: typing.Callable[[], T_Result],
        image_edit: typing.Callable[[], T_Result],
        image_variation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UsageImagesRequestSourcesItem.IMAGE_GENERATION:
            return image_generation()
        if self is UsageImagesRequestSourcesItem.IMAGE_EDIT:
            return image_edit()
        if self is UsageImagesRequestSourcesItem.IMAGE_VARIATION:
            return image_variation()
