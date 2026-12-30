

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchReconciledMetadataIsAccessibleForFree(enum.StrEnum):
    """
    Indicates if the dataset is available for free or behind a paywal http://schema.org/isAccessibleForFree
    """

    BOOLEAN_WITH_UNDEFINED_UNDEFINED = "BOOLEAN_WITH_UNDEFINED_UNDEFINED"
    BOOLEAN_WITH_UNDEFINED_TRUE = "BOOLEAN_WITH_UNDEFINED_TRUE"
    BOOLEAN_WITH_UNDEFINED_FALSE = "BOOLEAN_WITH_UNDEFINED_FALSE"

    def visit(
        self,
        boolean_with_undefined_undefined: typing.Callable[[], T_Result],
        boolean_with_undefined_true: typing.Callable[[], T_Result],
        boolean_with_undefined_false: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchReconciledMetadataIsAccessibleForFree.BOOLEAN_WITH_UNDEFINED_UNDEFINED:
            return boolean_with_undefined_undefined()
        if self is ResearchScienceSearchReconciledMetadataIsAccessibleForFree.BOOLEAN_WITH_UNDEFINED_TRUE:
            return boolean_with_undefined_true()
        if self is ResearchScienceSearchReconciledMetadataIsAccessibleForFree.BOOLEAN_WITH_UNDEFINED_FALSE:
            return boolean_with_undefined_false()
