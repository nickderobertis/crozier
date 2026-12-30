

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageSource(enum.StrEnum):
    INFERRED_IMAGE_SOURCE_UNKNOWN = "INFERRED_IMAGE_SOURCE_UNKNOWN"
    INFERRED_IMAGE_SOURCE_WEB_INDEX = "INFERRED_IMAGE_SOURCE_WEB_INDEX"
    INFERRED_IMAGE_SOURCE_OVERLAY = "INFERRED_IMAGE_SOURCE_OVERLAY"
    INFERRED_IMAGE_SOURCE_SCARAB = "INFERRED_IMAGE_SOURCE_SCARAB"

    def visit(
        self,
        inferred_image_source_unknown: typing.Callable[[], T_Result],
        inferred_image_source_web_index: typing.Callable[[], T_Result],
        inferred_image_source_overlay: typing.Callable[[], T_Result],
        inferred_image_source_scarab: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageSource.INFERRED_IMAGE_SOURCE_UNKNOWN
        ):
            return inferred_image_source_unknown()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageSource.INFERRED_IMAGE_SOURCE_WEB_INDEX
        ):
            return inferred_image_source_web_index()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageSource.INFERRED_IMAGE_SOURCE_OVERLAY
        ):
            return inferred_image_source_overlay()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageSource.INFERRED_IMAGE_SOURCE_SCARAB
        ):
            return inferred_image_source_scarab()
