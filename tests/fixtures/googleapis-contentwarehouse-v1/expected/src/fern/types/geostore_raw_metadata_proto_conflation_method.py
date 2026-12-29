

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRawMetadataProtoConflationMethod(enum.StrEnum):
    """
    Method to use when conflating together RawDataProto values at the same key NB: If you add a new ConflationMethod, then you must add the corresponding logic to MergeRawData to conflate the RawDataProto values using this method.
    """

    CONFLATION_PICK_FIRST_VALUE = "CONFLATION_PICK_FIRST_VALUE"
    CONFLATION_UNION_CSV = "CONFLATION_UNION_CSV"
    CONFLATION_SUM = "CONFLATION_SUM"

    def visit(
        self,
        conflation_pick_first_value: typing.Callable[[], T_Result],
        conflation_union_csv: typing.Callable[[], T_Result],
        conflation_sum: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRawMetadataProtoConflationMethod.CONFLATION_PICK_FIRST_VALUE:
            return conflation_pick_first_value()
        if self is GeostoreRawMetadataProtoConflationMethod.CONFLATION_UNION_CSV:
            return conflation_union_csv()
        if self is GeostoreRawMetadataProtoConflationMethod.CONFLATION_SUM:
            return conflation_sum()
