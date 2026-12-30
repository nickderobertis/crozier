

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryShoppingProductInformationVersionedProductInformationSetModelType(enum.StrEnum):
    """
    The type of the model.
    """

    MODEL_TYPE_UNKNOWN = "MODEL_TYPE_UNKNOWN"
    MODEL_TYPE_PRODUCTNET = "MODEL_TYPE_PRODUCTNET"
    MODEL_TYPE_PRIMI_GENERIC = "MODEL_TYPE_PRIMI_GENERIC"

    def visit(
        self,
        model_type_unknown: typing.Callable[[], T_Result],
        model_type_productnet: typing.Callable[[], T_Result],
        model_type_primi_generic: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryShoppingProductInformationVersionedProductInformationSetModelType.MODEL_TYPE_UNKNOWN:
            return model_type_unknown()
        if (
            self
            is ImageRepositoryShoppingProductInformationVersionedProductInformationSetModelType.MODEL_TYPE_PRODUCTNET
        ):
            return model_type_productnet()
        if (
            self
            is ImageRepositoryShoppingProductInformationVersionedProductInformationSetModelType.MODEL_TYPE_PRIMI_GENERIC
        ):
            return model_type_primi_generic()
