

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoThumbnailsThumbnailScoreType(enum.StrEnum):
    TYPE_UNKNOWN = "TYPE_UNKNOWN"
    TYPE_RACY = "TYPE_RACY"
    TYPE_QUALITY = "TYPE_QUALITY"
    TYPE_JOY_FACE = "TYPE_JOY_FACE"
    TYPE_EYE_OPEN = "TYPE_EYE_OPEN"
    TYPE_FACE_RATIO = "TYPE_FACE_RATIO"
    TYPE_SHARPNESS = "TYPE_SHARPNESS"
    TYPE_COLORFULNESS = "TYPE_COLORFULNESS"
    TYPE_NIMA = "TYPE_NIMA"
    TYPE_STARBURST = "TYPE_STARBURST"
    TYPE_RACY_RATING = "TYPE_RACY_RATING"
    TYPE_RACY_WATCHPAGE = "TYPE_RACY_WATCHPAGE"
    TYPE_RACY_LOCKUP = "TYPE_RACY_LOCKUP"
    TYPE_RACY_WATCHPAGE_FLAGGED = "TYPE_RACY_WATCHPAGE_FLAGGED"
    TYPE_STARBURST_EMBEDDING = "TYPE_STARBURST_EMBEDDING"
    TYPE_FACE = "TYPE_FACE"
    TYPE_FDENSE_PCA = "TYPE_FDENSE_PCA"
    TYPE_FDENSE_PCA_MOE = "TYPE_FDENSE_PCA_MOE"
    TYPE_FNET_LOGREG = "TYPE_FNET_LOGREG"
    TYPE_FNET_TOPICALITY = "TYPE_FNET_TOPICALITY"
    TYPE_LOGO = "TYPE_LOGO"
    TYPE_NEAR_DUP = "TYPE_NEAR_DUP"
    TYPE_OCR = "TYPE_OCR"
    TYPE_OCR_UNIGRAMS = "TYPE_OCR_UNIGRAMS"
    TYPE_OCR_UNIGRAMS_NON_TRIVIAL = "TYPE_OCR_UNIGRAMS_NON_TRIVIAL"
    TYPE_PINKY_FRAMING = "TYPE_PINKY_FRAMING"
    TYPE_PQC_PORN_CHANNEL_DISPLAY_NAME = "TYPE_PQC_PORN_CHANNEL_DISPLAY_NAME"
    TYPE_PQC_PORN_DESCRIPTION = "TYPE_PQC_PORN_DESCRIPTION"
    TYPE_PQC_PORN_TITLE = "TYPE_PQC_PORN_TITLE"
    TYPE_PQC_VIOLENCE_CHANNEL_DISPLAY_NAME = "TYPE_PQC_VIOLENCE_CHANNEL_DISPLAY_NAME"
    TYPE_PQC_VIOLENCE_DESCRIPTION = "TYPE_PQC_VIOLENCE_DESCRIPTION"
    TYPE_PQC_VIOLENCE_TITLE = "TYPE_PQC_VIOLENCE_TITLE"
    TYPE_SAFESEARCH = "TYPE_SAFESEARCH"
    TYPE_SAFESEARCH_PINKY = "TYPE_SAFESEARCH_PINKY"
    TYPE_STARBURST_COMPRESSED = "TYPE_STARBURST_COMPRESSED"
    TYPE_STARBURST_TOKENS = "TYPE_STARBURST_TOKENS"
    TYPE_MACRO_MARKERS = "TYPE_MACRO_MARKERS"
    TYPE_THUMB_QUERY_EMBEDDING = "TYPE_THUMB_QUERY_EMBEDDING"
    TYPE_COLOR_SAMPLING = "TYPE_COLOR_SAMPLING"
    TYPE_ENGAGINESS = "TYPE_ENGAGINESS"

    def visit(
        self,
        type_unknown: typing.Callable[[], T_Result],
        type_racy: typing.Callable[[], T_Result],
        type_quality: typing.Callable[[], T_Result],
        type_joy_face: typing.Callable[[], T_Result],
        type_eye_open: typing.Callable[[], T_Result],
        type_face_ratio: typing.Callable[[], T_Result],
        type_sharpness: typing.Callable[[], T_Result],
        type_colorfulness: typing.Callable[[], T_Result],
        type_nima: typing.Callable[[], T_Result],
        type_starburst: typing.Callable[[], T_Result],
        type_racy_rating: typing.Callable[[], T_Result],
        type_racy_watchpage: typing.Callable[[], T_Result],
        type_racy_lockup: typing.Callable[[], T_Result],
        type_racy_watchpage_flagged: typing.Callable[[], T_Result],
        type_starburst_embedding: typing.Callable[[], T_Result],
        type_face: typing.Callable[[], T_Result],
        type_fdense_pca: typing.Callable[[], T_Result],
        type_fdense_pca_moe: typing.Callable[[], T_Result],
        type_fnet_logreg: typing.Callable[[], T_Result],
        type_fnet_topicality: typing.Callable[[], T_Result],
        type_logo: typing.Callable[[], T_Result],
        type_near_dup: typing.Callable[[], T_Result],
        type_ocr: typing.Callable[[], T_Result],
        type_ocr_unigrams: typing.Callable[[], T_Result],
        type_ocr_unigrams_non_trivial: typing.Callable[[], T_Result],
        type_pinky_framing: typing.Callable[[], T_Result],
        type_pqc_porn_channel_display_name: typing.Callable[[], T_Result],
        type_pqc_porn_description: typing.Callable[[], T_Result],
        type_pqc_porn_title: typing.Callable[[], T_Result],
        type_pqc_violence_channel_display_name: typing.Callable[[], T_Result],
        type_pqc_violence_description: typing.Callable[[], T_Result],
        type_pqc_violence_title: typing.Callable[[], T_Result],
        type_safesearch: typing.Callable[[], T_Result],
        type_safesearch_pinky: typing.Callable[[], T_Result],
        type_starburst_compressed: typing.Callable[[], T_Result],
        type_starburst_tokens: typing.Callable[[], T_Result],
        type_macro_markers: typing.Callable[[], T_Result],
        type_thumb_query_embedding: typing.Callable[[], T_Result],
        type_color_sampling: typing.Callable[[], T_Result],
        type_engaginess: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoThumbnailsThumbnailScoreType.TYPE_UNKNOWN:
            return type_unknown()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_RACY:
            return type_racy()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_QUALITY:
            return type_quality()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_JOY_FACE:
            return type_joy_face()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_EYE_OPEN:
            return type_eye_open()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_FACE_RATIO:
            return type_face_ratio()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_SHARPNESS:
            return type_sharpness()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_COLORFULNESS:
            return type_colorfulness()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_NIMA:
            return type_nima()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_STARBURST:
            return type_starburst()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_RACY_RATING:
            return type_racy_rating()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_RACY_WATCHPAGE:
            return type_racy_watchpage()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_RACY_LOCKUP:
            return type_racy_lockup()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_RACY_WATCHPAGE_FLAGGED:
            return type_racy_watchpage_flagged()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_STARBURST_EMBEDDING:
            return type_starburst_embedding()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_FACE:
            return type_face()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_FDENSE_PCA:
            return type_fdense_pca()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_FDENSE_PCA_MOE:
            return type_fdense_pca_moe()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_FNET_LOGREG:
            return type_fnet_logreg()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_FNET_TOPICALITY:
            return type_fnet_topicality()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_LOGO:
            return type_logo()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_NEAR_DUP:
            return type_near_dup()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_OCR:
            return type_ocr()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_OCR_UNIGRAMS:
            return type_ocr_unigrams()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_OCR_UNIGRAMS_NON_TRIVIAL:
            return type_ocr_unigrams_non_trivial()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_PINKY_FRAMING:
            return type_pinky_framing()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_PQC_PORN_CHANNEL_DISPLAY_NAME:
            return type_pqc_porn_channel_display_name()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_PQC_PORN_DESCRIPTION:
            return type_pqc_porn_description()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_PQC_PORN_TITLE:
            return type_pqc_porn_title()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_PQC_VIOLENCE_CHANNEL_DISPLAY_NAME:
            return type_pqc_violence_channel_display_name()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_PQC_VIOLENCE_DESCRIPTION:
            return type_pqc_violence_description()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_PQC_VIOLENCE_TITLE:
            return type_pqc_violence_title()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_SAFESEARCH:
            return type_safesearch()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_SAFESEARCH_PINKY:
            return type_safesearch_pinky()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_STARBURST_COMPRESSED:
            return type_starburst_compressed()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_STARBURST_TOKENS:
            return type_starburst_tokens()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_MACRO_MARKERS:
            return type_macro_markers()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_THUMB_QUERY_EMBEDDING:
            return type_thumb_query_embedding()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_COLOR_SAMPLING:
            return type_color_sampling()
        if self is VideoThumbnailsThumbnailScoreType.TYPE_ENGAGINESS:
            return type_engaginess()
