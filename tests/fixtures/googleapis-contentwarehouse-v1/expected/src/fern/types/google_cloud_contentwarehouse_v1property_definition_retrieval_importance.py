

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance(enum.StrEnum):
    """
    The retrieval importance of the property during search.
    """

    RETRIEVAL_IMPORTANCE_UNSPECIFIED = "RETRIEVAL_IMPORTANCE_UNSPECIFIED"
    HIGHEST = "HIGHEST"
    HIGHER = "HIGHER"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    LOWEST = "LOWEST"

    def visit(
        self,
        retrieval_importance_unspecified: typing.Callable[[], T_Result],
        highest: typing.Callable[[], T_Result],
        higher: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        lowest: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance.RETRIEVAL_IMPORTANCE_UNSPECIFIED:
            return retrieval_importance_unspecified()
        if self is GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance.HIGHEST:
            return highest()
        if self is GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance.HIGHER:
            return higher()
        if self is GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance.HIGH:
            return high()
        if self is GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance.MEDIUM:
            return medium()
        if self is GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance.LOW:
            return low()
        if self is GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance.LOWEST:
            return lowest()
