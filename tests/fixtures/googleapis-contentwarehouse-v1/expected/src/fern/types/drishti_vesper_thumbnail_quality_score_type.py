

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperThumbnailQualityScoreType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    PHOTO_QUALITY = "PHOTO_QUALITY"
    PAMIR_IMAGE_QUALITY = "PAMIR_IMAGE_QUALITY"
    VIDEO_THUMB_QUALITY = "VIDEO_THUMB_QUALITY"
    SALIENCY = "SALIENCY"
    COMPLEXITY = "COMPLEXITY"
    SHARPNESS = "SHARPNESS"
    CLOSE_UP = "CLOSE_UP"
    BEEHIVE_QUALITY = "BEEHIVE_QUALITY"
    ICONIC_FACE = "ICONIC_FACE"
    DUMMY = "DUMMY"
    COLORFULNESS = "COLORFULNESS"
    MOTION = "MOTION"
    RETENTION_STATS = "RETENTION_STATS"
    FACIAL_EXPRESSION = "FACIAL_EXPRESSION"
    MATCHING = "MATCHING"
    LUCKYSHOT_SHARPNESS = "LUCKYSHOT_SHARPNESS"
    SINGLE_FACE_MODULE = "SINGLE_FACE_MODULE"
    TITLE_MATCHING = "TITLE_MATCHING"
    FACE_CLUSTERING = "FACE_CLUSTERING"
    FACE_MATCHING = "FACE_MATCHING"
    RACY_SCORE = "RACY_SCORE"
    NON_RACY_SCORE = "NON_RACY_SCORE"
    SALIENCY_COVERAGE = "SALIENCY_COVERAGE"
    AUDIENCE_WATCH_DATA = "AUDIENCE_WATCH_DATA"
    AUDIENCE_REWATCH_DATA = "AUDIENCE_REWATCH_DATA"
    AUDIENCE_REWIND_RATIO = "AUDIENCE_REWIND_RATIO"
    AUDIENCE_DROPOFF_RATIO = "AUDIENCE_DROPOFF_RATIO"
    HIGHLIGHT_SCORE = "HIGHLIGHT_SCORE"
    JOY_FACE = "JOY_FACE"
    EYE_OPEN = "EYE_OPEN"
    FACE_RATIO = "FACE_RATIO"
    OCR_RACY_SCORE = "OCR_RACY_SCORE"
    SHOT_BOUNDARY = "SHOT_BOUNDARY"
    NIMA = "NIMA"
    FOREGROUND_MOTION_SALIENCY = "FOREGROUND_MOTION_SALIENCY"
    PAGE_QUALITY = "PAGE_QUALITY"
    GLOBAL_MOTION = "GLOBAL_MOTION"
    CHAPTER_TITLE_MATCHING = "CHAPTER_TITLE_MATCHING"
    DBSCAN_FRAME_CHAPTER_SIMILARITY = "DBSCAN_FRAME_CHAPTER_SIMILARITY"
    EYES_NOT_VISIBLY_CLOSED = "EYES_NOT_VISIBLY_CLOSED"
    ENGAGINESS = "ENGAGINESS"
    MERGED = "MERGED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        photo_quality: typing.Callable[[], T_Result],
        pamir_image_quality: typing.Callable[[], T_Result],
        video_thumb_quality: typing.Callable[[], T_Result],
        saliency: typing.Callable[[], T_Result],
        complexity: typing.Callable[[], T_Result],
        sharpness: typing.Callable[[], T_Result],
        close_up: typing.Callable[[], T_Result],
        beehive_quality: typing.Callable[[], T_Result],
        iconic_face: typing.Callable[[], T_Result],
        dummy: typing.Callable[[], T_Result],
        colorfulness: typing.Callable[[], T_Result],
        motion: typing.Callable[[], T_Result],
        retention_stats: typing.Callable[[], T_Result],
        facial_expression: typing.Callable[[], T_Result],
        matching: typing.Callable[[], T_Result],
        luckyshot_sharpness: typing.Callable[[], T_Result],
        single_face_module: typing.Callable[[], T_Result],
        title_matching: typing.Callable[[], T_Result],
        face_clustering: typing.Callable[[], T_Result],
        face_matching: typing.Callable[[], T_Result],
        racy_score: typing.Callable[[], T_Result],
        non_racy_score: typing.Callable[[], T_Result],
        saliency_coverage: typing.Callable[[], T_Result],
        audience_watch_data: typing.Callable[[], T_Result],
        audience_rewatch_data: typing.Callable[[], T_Result],
        audience_rewind_ratio: typing.Callable[[], T_Result],
        audience_dropoff_ratio: typing.Callable[[], T_Result],
        highlight_score: typing.Callable[[], T_Result],
        joy_face: typing.Callable[[], T_Result],
        eye_open: typing.Callable[[], T_Result],
        face_ratio: typing.Callable[[], T_Result],
        ocr_racy_score: typing.Callable[[], T_Result],
        shot_boundary: typing.Callable[[], T_Result],
        nima: typing.Callable[[], T_Result],
        foreground_motion_saliency: typing.Callable[[], T_Result],
        page_quality: typing.Callable[[], T_Result],
        global_motion: typing.Callable[[], T_Result],
        chapter_title_matching: typing.Callable[[], T_Result],
        dbscan_frame_chapter_similarity: typing.Callable[[], T_Result],
        eyes_not_visibly_closed: typing.Callable[[], T_Result],
        engaginess: typing.Callable[[], T_Result],
        merged: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiVesperThumbnailQualityScoreType.UNKNOWN:
            return unknown()
        if self is DrishtiVesperThumbnailQualityScoreType.PHOTO_QUALITY:
            return photo_quality()
        if self is DrishtiVesperThumbnailQualityScoreType.PAMIR_IMAGE_QUALITY:
            return pamir_image_quality()
        if self is DrishtiVesperThumbnailQualityScoreType.VIDEO_THUMB_QUALITY:
            return video_thumb_quality()
        if self is DrishtiVesperThumbnailQualityScoreType.SALIENCY:
            return saliency()
        if self is DrishtiVesperThumbnailQualityScoreType.COMPLEXITY:
            return complexity()
        if self is DrishtiVesperThumbnailQualityScoreType.SHARPNESS:
            return sharpness()
        if self is DrishtiVesperThumbnailQualityScoreType.CLOSE_UP:
            return close_up()
        if self is DrishtiVesperThumbnailQualityScoreType.BEEHIVE_QUALITY:
            return beehive_quality()
        if self is DrishtiVesperThumbnailQualityScoreType.ICONIC_FACE:
            return iconic_face()
        if self is DrishtiVesperThumbnailQualityScoreType.DUMMY:
            return dummy()
        if self is DrishtiVesperThumbnailQualityScoreType.COLORFULNESS:
            return colorfulness()
        if self is DrishtiVesperThumbnailQualityScoreType.MOTION:
            return motion()
        if self is DrishtiVesperThumbnailQualityScoreType.RETENTION_STATS:
            return retention_stats()
        if self is DrishtiVesperThumbnailQualityScoreType.FACIAL_EXPRESSION:
            return facial_expression()
        if self is DrishtiVesperThumbnailQualityScoreType.MATCHING:
            return matching()
        if self is DrishtiVesperThumbnailQualityScoreType.LUCKYSHOT_SHARPNESS:
            return luckyshot_sharpness()
        if self is DrishtiVesperThumbnailQualityScoreType.SINGLE_FACE_MODULE:
            return single_face_module()
        if self is DrishtiVesperThumbnailQualityScoreType.TITLE_MATCHING:
            return title_matching()
        if self is DrishtiVesperThumbnailQualityScoreType.FACE_CLUSTERING:
            return face_clustering()
        if self is DrishtiVesperThumbnailQualityScoreType.FACE_MATCHING:
            return face_matching()
        if self is DrishtiVesperThumbnailQualityScoreType.RACY_SCORE:
            return racy_score()
        if self is DrishtiVesperThumbnailQualityScoreType.NON_RACY_SCORE:
            return non_racy_score()
        if self is DrishtiVesperThumbnailQualityScoreType.SALIENCY_COVERAGE:
            return saliency_coverage()
        if self is DrishtiVesperThumbnailQualityScoreType.AUDIENCE_WATCH_DATA:
            return audience_watch_data()
        if self is DrishtiVesperThumbnailQualityScoreType.AUDIENCE_REWATCH_DATA:
            return audience_rewatch_data()
        if self is DrishtiVesperThumbnailQualityScoreType.AUDIENCE_REWIND_RATIO:
            return audience_rewind_ratio()
        if self is DrishtiVesperThumbnailQualityScoreType.AUDIENCE_DROPOFF_RATIO:
            return audience_dropoff_ratio()
        if self is DrishtiVesperThumbnailQualityScoreType.HIGHLIGHT_SCORE:
            return highlight_score()
        if self is DrishtiVesperThumbnailQualityScoreType.JOY_FACE:
            return joy_face()
        if self is DrishtiVesperThumbnailQualityScoreType.EYE_OPEN:
            return eye_open()
        if self is DrishtiVesperThumbnailQualityScoreType.FACE_RATIO:
            return face_ratio()
        if self is DrishtiVesperThumbnailQualityScoreType.OCR_RACY_SCORE:
            return ocr_racy_score()
        if self is DrishtiVesperThumbnailQualityScoreType.SHOT_BOUNDARY:
            return shot_boundary()
        if self is DrishtiVesperThumbnailQualityScoreType.NIMA:
            return nima()
        if self is DrishtiVesperThumbnailQualityScoreType.FOREGROUND_MOTION_SALIENCY:
            return foreground_motion_saliency()
        if self is DrishtiVesperThumbnailQualityScoreType.PAGE_QUALITY:
            return page_quality()
        if self is DrishtiVesperThumbnailQualityScoreType.GLOBAL_MOTION:
            return global_motion()
        if self is DrishtiVesperThumbnailQualityScoreType.CHAPTER_TITLE_MATCHING:
            return chapter_title_matching()
        if self is DrishtiVesperThumbnailQualityScoreType.DBSCAN_FRAME_CHAPTER_SIMILARITY:
            return dbscan_frame_chapter_similarity()
        if self is DrishtiVesperThumbnailQualityScoreType.EYES_NOT_VISIBLY_CLOSED:
            return eyes_not_visibly_closed()
        if self is DrishtiVesperThumbnailQualityScoreType.ENGAGINESS:
            return engaginess()
        if self is DrishtiVesperThumbnailQualityScoreType.MERGED:
            return merged()
