

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsRoomAnnotationLogType(enum.StrEnum):
    """
    The annotation type mentioned in the query.
    """

    NO_ROOM_ANNOTATION = "NO_ROOM_ANNOTATION"
    ROOM_ID_ANNOTATION = "ROOM_ID_ANNOTATION"
    ROOM_TYPE_ANNOTATION = "ROOM_TYPE_ANNOTATION"
    ROOM_TEXT_ANNOTATION = "ROOM_TEXT_ANNOTATION"

    def visit(
        self,
        no_room_annotation: typing.Callable[[], T_Result],
        room_id_annotation: typing.Callable[[], T_Result],
        room_type_annotation: typing.Callable[[], T_Result],
        room_text_annotation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsRoomAnnotationLogType.NO_ROOM_ANNOTATION:
            return no_room_annotation()
        if self is AssistantLogsRoomAnnotationLogType.ROOM_ID_ANNOTATION:
            return room_id_annotation()
        if self is AssistantLogsRoomAnnotationLogType.ROOM_TYPE_ANNOTATION:
            return room_type_annotation()
        if self is AssistantLogsRoomAnnotationLogType.ROOM_TEXT_ANNOTATION:
            return room_text_annotation()
