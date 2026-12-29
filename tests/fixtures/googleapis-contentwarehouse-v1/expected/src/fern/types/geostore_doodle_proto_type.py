

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreDoodleProtoType(enum.StrEnum):
    """
    The type of this feature -- see comments above.
    """

    TYPE_ANY = "TYPE_ANY"
    TYPE_USER_DEFINED_LABEL = "TYPE_USER_DEFINED_LABEL"
    TYPE_POINT_ANNOTATION = "TYPE_POINT_ANNOTATION"
    TYPE_LINE_ANNOTATION = "TYPE_LINE_ANNOTATION"
    TYPE_AREA_ANNOTATION = "TYPE_AREA_ANNOTATION"

    def visit(
        self,
        type_any: typing.Callable[[], T_Result],
        type_user_defined_label: typing.Callable[[], T_Result],
        type_point_annotation: typing.Callable[[], T_Result],
        type_line_annotation: typing.Callable[[], T_Result],
        type_area_annotation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreDoodleProtoType.TYPE_ANY:
            return type_any()
        if self is GeostoreDoodleProtoType.TYPE_USER_DEFINED_LABEL:
            return type_user_defined_label()
        if self is GeostoreDoodleProtoType.TYPE_POINT_ANNOTATION:
            return type_point_annotation()
        if self is GeostoreDoodleProtoType.TYPE_LINE_ANNOTATION:
            return type_line_annotation()
        if self is GeostoreDoodleProtoType.TYPE_AREA_ANNOTATION:
            return type_area_annotation()
