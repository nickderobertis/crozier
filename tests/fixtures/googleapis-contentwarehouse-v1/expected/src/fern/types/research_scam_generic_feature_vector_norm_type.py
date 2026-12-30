

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScamGenericFeatureVectorNormType(enum.StrEnum):
    """
    Describes if data has been normalized and the type.
    """

    NONE = "NONE"
    UNITL2NORM = "UNITL2NORM"
    STDGAUSSNORM = "STDGAUSSNORM"
    UNITL1NORM = "UNITL1NORM"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        unitl2norm: typing.Callable[[], T_Result],
        stdgaussnorm: typing.Callable[[], T_Result],
        unitl1norm: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScamGenericFeatureVectorNormType.NONE:
            return none()
        if self is ResearchScamGenericFeatureVectorNormType.UNITL2NORM:
            return unitl2norm()
        if self is ResearchScamGenericFeatureVectorNormType.STDGAUSSNORM:
            return stdgaussnorm()
        if self is ResearchScamGenericFeatureVectorNormType.UNITL1NORM:
            return unitl1norm()
