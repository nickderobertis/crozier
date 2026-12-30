

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClassifierPornQueryClassifierOutputCsaiClassification(enum.StrEnum):
    """
    This field is only filled for the CSAI vertical.
    """

    NOT_PROTECTED = "NOT_PROTECTED"
    PROTECTED = "PROTECTED"
    STRONGLY_PROTECTED = "STRONGLY_PROTECTED"

    def visit(
        self,
        not_protected: typing.Callable[[], T_Result],
        protected: typing.Callable[[], T_Result],
        strongly_protected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClassifierPornQueryClassifierOutputCsaiClassification.NOT_PROTECTED:
            return not_protected()
        if self is ClassifierPornQueryClassifierOutputCsaiClassification.PROTECTED:
            return protected()
        if self is ClassifierPornQueryClassifierOutputCsaiClassification.STRONGLY_PROTECTED:
            return strongly_protected()
