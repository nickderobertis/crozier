

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryShoppingProductInformationProductInformationTokenGroupModel(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    KMEANS = "KMEANS"
    KMEANSV2 = "KMEANSV2"
    KMEANSV3 = "KMEANSV3"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        kmeans: typing.Callable[[], T_Result],
        kmeansv2: typing.Callable[[], T_Result],
        kmeansv3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryShoppingProductInformationProductInformationTokenGroupModel.UNKNOWN:
            return unknown()
        if self is ImageRepositoryShoppingProductInformationProductInformationTokenGroupModel.KMEANS:
            return kmeans()
        if self is ImageRepositoryShoppingProductInformationProductInformationTokenGroupModel.KMEANSV2:
            return kmeansv2()
        if self is ImageRepositoryShoppingProductInformationProductInformationTokenGroupModel.KMEANSV3:
            return kmeansv3()
