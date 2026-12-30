

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityWebanswersVideoTranscriptAnnotationsTranscriptSource(enum.StrEnum):
    VIDEO_TRANSCRIPT_SOURCE_UNKNOWN = "VIDEO_TRANSCRIPT_SOURCE_UNKNOWN"
    VIDEO_TRANSCRIPT_SOURCE_YT = "VIDEO_TRANSCRIPT_SOURCE_YT"
    VIDEO_TRANSCRIPT_SOURCE_S3 = "VIDEO_TRANSCRIPT_SOURCE_S3"
    VIDEO_TRANSCRIPT_SOURCE_EXPERIMENTAL = "VIDEO_TRANSCRIPT_SOURCE_EXPERIMENTAL"

    def visit(
        self,
        video_transcript_source_unknown: typing.Callable[[], T_Result],
        video_transcript_source_yt: typing.Callable[[], T_Result],
        video_transcript_source_s3: typing.Callable[[], T_Result],
        video_transcript_source_experimental: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityWebanswersVideoTranscriptAnnotationsTranscriptSource.VIDEO_TRANSCRIPT_SOURCE_UNKNOWN:
            return video_transcript_source_unknown()
        if self is QualityWebanswersVideoTranscriptAnnotationsTranscriptSource.VIDEO_TRANSCRIPT_SOURCE_YT:
            return video_transcript_source_yt()
        if self is QualityWebanswersVideoTranscriptAnnotationsTranscriptSource.VIDEO_TRANSCRIPT_SOURCE_S3:
            return video_transcript_source_s3()
        if self is QualityWebanswersVideoTranscriptAnnotationsTranscriptSource.VIDEO_TRANSCRIPT_SOURCE_EXPERIMENTAL:
            return video_transcript_source_experimental()
