

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsStructureAnnotationLogType(enum.StrEnum):
    """
    The annotation type mentioned in the query.
    """

    NO_STRUCTURE_ANNOTATION = "NO_STRUCTURE_ANNOTATION"
    STRUCTURE_ID_ANNOTATION = "STRUCTURE_ID_ANNOTATION"
    STRUCTURE_TEXT_ANNOTATION = "STRUCTURE_TEXT_ANNOTATION"

    def visit(
        self,
        no_structure_annotation: typing.Callable[[], T_Result],
        structure_id_annotation: typing.Callable[[], T_Result],
        structure_text_annotation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsStructureAnnotationLogType.NO_STRUCTURE_ANNOTATION:
            return no_structure_annotation()
        if self is AssistantLogsStructureAnnotationLogType.STRUCTURE_ID_ANNOTATION:
            return structure_id_annotation()
        if self is AssistantLogsStructureAnnotationLogType.STRUCTURE_TEXT_ANNOTATION:
            return structure_text_annotation()
