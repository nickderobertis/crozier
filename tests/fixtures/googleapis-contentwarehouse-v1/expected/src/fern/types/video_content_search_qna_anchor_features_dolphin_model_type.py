

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchQnaAnchorFeaturesDolphinModelType(enum.StrEnum):
    DOLPHIN_MODEL_TYPE_UNKNOWN = "DOLPHIN_MODEL_TYPE_UNKNOWN"
    VIDEO_QA_TEACHER_V2 = "VIDEO_QA_TEACHER_V2"
    VIDEO_QA_V11 = "VIDEO_QA_V11"

    def visit(
        self,
        dolphin_model_type_unknown: typing.Callable[[], T_Result],
        video_qa_teacher_v2: typing.Callable[[], T_Result],
        video_qa_v11: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchQnaAnchorFeaturesDolphinModelType.DOLPHIN_MODEL_TYPE_UNKNOWN:
            return dolphin_model_type_unknown()
        if self is VideoContentSearchQnaAnchorFeaturesDolphinModelType.VIDEO_QA_TEACHER_V2:
            return video_qa_teacher_v2()
        if self is VideoContentSearchQnaAnchorFeaturesDolphinModelType.VIDEO_QA_V11:
            return video_qa_v11()
