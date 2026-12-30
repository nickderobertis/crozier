

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScamGenericFeatureVectorFeatureType(enum.StrEnum):
    """
    Describes the type of feature values.
    """

    UNKNOWN = "UNKNOWN"
    INT64 = "INT64"
    FLOAT = "FLOAT"
    DOUBLE = "DOUBLE"
    STRING = "STRING"
    BINARY = "BINARY"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        int64: typing.Callable[[], T_Result],
        float_: typing.Callable[[], T_Result],
        double: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
        binary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScamGenericFeatureVectorFeatureType.UNKNOWN:
            return unknown()
        if self is ResearchScamGenericFeatureVectorFeatureType.INT64:
            return int64()
        if self is ResearchScamGenericFeatureVectorFeatureType.FLOAT:
            return float_()
        if self is ResearchScamGenericFeatureVectorFeatureType.DOUBLE:
            return double()
        if self is ResearchScamGenericFeatureVectorFeatureType.STRING:
            return string()
        if self is ResearchScamGenericFeatureVectorFeatureType.BINARY:
            return binary()
