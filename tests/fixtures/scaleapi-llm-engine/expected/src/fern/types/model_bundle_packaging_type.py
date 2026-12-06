

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelBundlePackagingType(enum.StrEnum):
    """
    The canonical list of possible packaging types for Model Bundles.

    These values broadly determine how the model endpoint will obtain its code & dependencies.
    """

    CLOUDPICKLE = "cloudpickle"
    ZIP = "zip"
    LIRA = "lira"

    def visit(
        self,
        cloudpickle: typing.Callable[[], T_Result],
        zip: typing.Callable[[], T_Result],
        lira: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelBundlePackagingType.CLOUDPICKLE:
            return cloudpickle()
        if self is ModelBundlePackagingType.ZIP:
            return zip()
        if self is ModelBundlePackagingType.LIRA:
            return lira()
