

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingVideosAsrTranscriptRepairAnnotationGibberishResult(enum.StrEnum):
    UNDEFINED_GIBBERISH_RESULT = "UNDEFINED_GIBBERISH_RESULT"
    NOT_GIBBERISH = "NOT_GIBBERISH"
    IS_GIBBERISH = "IS_GIBBERISH"
    GIBBERISH_UNSUPPORTED_LANGUAGE = "GIBBERISH_UNSUPPORTED_LANGUAGE"
    GIBBERISH_DECLINED = "GIBBERISH_DECLINED"
    GIBBERISH_DETECTION_FAILED = "GIBBERISH_DETECTION_FAILED"

    def visit(
        self,
        undefined_gibberish_result: typing.Callable[[], T_Result],
        not_gibberish: typing.Callable[[], T_Result],
        is_gibberish: typing.Callable[[], T_Result],
        gibberish_unsupported_language: typing.Callable[[], T_Result],
        gibberish_declined: typing.Callable[[], T_Result],
        gibberish_detection_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingVideosAsrTranscriptRepairAnnotationGibberishResult.UNDEFINED_GIBBERISH_RESULT:
            return undefined_gibberish_result()
        if self is IndexingVideosAsrTranscriptRepairAnnotationGibberishResult.NOT_GIBBERISH:
            return not_gibberish()
        if self is IndexingVideosAsrTranscriptRepairAnnotationGibberishResult.IS_GIBBERISH:
            return is_gibberish()
        if self is IndexingVideosAsrTranscriptRepairAnnotationGibberishResult.GIBBERISH_UNSUPPORTED_LANGUAGE:
            return gibberish_unsupported_language()
        if self is IndexingVideosAsrTranscriptRepairAnnotationGibberishResult.GIBBERISH_DECLINED:
            return gibberish_declined()
        if self is IndexingVideosAsrTranscriptRepairAnnotationGibberishResult.GIBBERISH_DETECTION_FAILED:
            return gibberish_detection_failed()
