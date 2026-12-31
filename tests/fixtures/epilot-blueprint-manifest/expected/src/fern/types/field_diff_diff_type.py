

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FieldDiffDiffType(enum.StrEnum):
    VALUE_CHANGED = "value_changed"
    FIELD_MISSING_IN_DESTINATION = "field_missing_in_destination"
    FIELD_MISSING_IN_SOURCE = "field_missing_in_source"
    TYPE_MISMATCH = "type_mismatch"

    def visit(
        self,
        value_changed: typing.Callable[[], T_Result],
        field_missing_in_destination: typing.Callable[[], T_Result],
        field_missing_in_source: typing.Callable[[], T_Result],
        type_mismatch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FieldDiffDiffType.VALUE_CHANGED:
            return value_changed()
        if self is FieldDiffDiffType.FIELD_MISSING_IN_DESTINATION:
            return field_missing_in_destination()
        if self is FieldDiffDiffType.FIELD_MISSING_IN_SOURCE:
            return field_missing_in_source()
        if self is FieldDiffDiffType.TYPE_MISMATCH:
            return type_mismatch()
