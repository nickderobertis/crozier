

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelBundleFrameworkType(enum.StrEnum):
    """
    The canonical list of possible machine learning frameworks of Model Bundles.
    """

    PYTORCH = "pytorch"
    TENSORFLOW = "tensorflow"
    CUSTOM_BASE_IMAGE = "custom_base_image"

    def visit(
        self,
        pytorch: typing.Callable[[], T_Result],
        tensorflow: typing.Callable[[], T_Result],
        custom_base_image: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelBundleFrameworkType.PYTORCH:
            return pytorch()
        if self is ModelBundleFrameworkType.TENSORFLOW:
            return tensorflow()
        if self is ModelBundleFrameworkType.CUSTOM_BASE_IMAGE:
            return custom_base_image()
