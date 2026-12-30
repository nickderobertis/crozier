

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageBaseVideoPreviewMetadataType(enum.StrEnum):
    """
    LINT.IfChange
    """

    VPREVIEW_TYPE8K = "VPREVIEW_TYPE_8K"
    VPREVIEW_TYPE30K = "VPREVIEW_TYPE_30K"
    VPREVIEW_TYPE90K = "VPREVIEW_TYPE_90K"
    VPREVIEW_TYPE300K24FPS = "VPREVIEW_TYPE_300K_24FPS"
    VPREVIEW_TYPE_VERTICAL30K = "VPREVIEW_TYPE_VERTICAL_30K"
    VPREVIEW_TYPE_VERTICAL90K = "VPREVIEW_TYPE_VERTICAL_90K"
    VPREVIEW_TYPE540K_ORIGINAL_HQ_LICENSED = "VPREVIEW_TYPE_540K_ORIGINAL_HQ_LICENSED"
    VPREVIEW_TYPE90K_SPORT_HIGHLIGHT = "VPREVIEW_TYPE_90K_SPORT_HIGHLIGHT"
    VPREVIEW_TYPE_VIDEO_ANSWER300K15SEC = "VPREVIEW_TYPE_VIDEO_ANSWER_300K_15SEC"
    VPREVIEW_TYPE_VIDEO_ANSWER300K6SEC = "VPREVIEW_TYPE_VIDEO_ANSWER_300K_6SEC"
    VPREVIEW_TENOR250K_PREVIEW = "VPREVIEW_TENOR_250K_PREVIEW"
    VPREVIEW_TENOR100K_OPTIMIZED_PREVIEW = "VPREVIEW_TENOR_100K_OPTIMIZED_PREVIEW"
    VPREVIEW_TENOR30K_OPTIMIZED_THUMBNAIL_PREVIEW = "VPREVIEW_TENOR_30K_OPTIMIZED_THUMBNAIL_PREVIEW"
    VPREVIEW_TENOR45K_OPTIMIZED90P_PREVIEW = "VPREVIEW_TENOR_45K_OPTIMIZED_90P_PREVIEW"
    VPREVIEW_TENOR50K_OPTIMIZED100P_PREVIEW = "VPREVIEW_TENOR_50K_OPTIMIZED_100P_PREVIEW"
    VPREVIEW_TENOR100K_OPTIMIZED200P_PREVIEW = "VPREVIEW_TENOR_100K_OPTIMIZED_200P_PREVIEW"
    VPREVIEW_TENOR50K_OPTIMIZED100W_PREVIEW = "VPREVIEW_TENOR_50K_OPTIMIZED_100W_PREVIEW"
    VPREVIEW_TENOR100K_OPTIMIZED200W_PREVIEW = "VPREVIEW_TENOR_100K_OPTIMIZED_200W_PREVIEW"
    VPREVIEW_TENOR250K_MEDIUM_PREVIEW = "VPREVIEW_TENOR_250K_MEDIUM_PREVIEW"
    VPREVIEW_TENOR250K_TINY_VIDEO_PREVIEW = "VPREVIEW_TENOR_250K_TINY_VIDEO_PREVIEW"
    VPREVIEW_TENOR250K_NANO_VIDEO_PREVIEW = "VPREVIEW_TENOR_250K_NANO_VIDEO_PREVIEW"
    VPREVIEW_TENOR100K_PREVIEW_MP4 = "VPREVIEW_TENOR_100K_PREVIEW_MP4"
    VPREVIEW_TENOR250K_MP4 = "VPREVIEW_TENOR_250K_MP4"
    VPREVIEW_TENOR250K_MP4AV = "VPREVIEW_TENOR_250K_MP4_AV"
    VPREVIEW_TENOR160K_TINY_MP4 = "VPREVIEW_TENOR_160K_TINY_MP4"
    VPREVIEW_TENOR75K_NANO_MP4 = "VPREVIEW_TENOR_75K_NANO_MP4"
    VPREVIEW_TENOR50K_FIXED100P_MP4 = "VPREVIEW_TENOR_50K_FIXED_100P_MP4"
    VPREVIEW_TENOR100K_FIXED200P_MP4 = "VPREVIEW_TENOR_100K_FIXED_200P_MP4"
    VPREVIEW_TENOR50K_FIXED100W_MP4 = "VPREVIEW_TENOR_50K_FIXED_100W_MP4"
    VPREVIEW_TENOR100K_FIXED200W_MP4 = "VPREVIEW_TENOR_100K_FIXED_200W_MP4"

    def visit(
        self,
        vpreview_type8k: typing.Callable[[], T_Result],
        vpreview_type30k: typing.Callable[[], T_Result],
        vpreview_type90k: typing.Callable[[], T_Result],
        vpreview_type300k24fps: typing.Callable[[], T_Result],
        vpreview_type_vertical30k: typing.Callable[[], T_Result],
        vpreview_type_vertical90k: typing.Callable[[], T_Result],
        vpreview_type540k_original_hq_licensed: typing.Callable[[], T_Result],
        vpreview_type90k_sport_highlight: typing.Callable[[], T_Result],
        vpreview_type_video_answer300k15sec: typing.Callable[[], T_Result],
        vpreview_type_video_answer300k6sec: typing.Callable[[], T_Result],
        vpreview_tenor250k_preview: typing.Callable[[], T_Result],
        vpreview_tenor100k_optimized_preview: typing.Callable[[], T_Result],
        vpreview_tenor30k_optimized_thumbnail_preview: typing.Callable[[], T_Result],
        vpreview_tenor45k_optimized90p_preview: typing.Callable[[], T_Result],
        vpreview_tenor50k_optimized100p_preview: typing.Callable[[], T_Result],
        vpreview_tenor100k_optimized200p_preview: typing.Callable[[], T_Result],
        vpreview_tenor50k_optimized100w_preview: typing.Callable[[], T_Result],
        vpreview_tenor100k_optimized200w_preview: typing.Callable[[], T_Result],
        vpreview_tenor250k_medium_preview: typing.Callable[[], T_Result],
        vpreview_tenor250k_tiny_video_preview: typing.Callable[[], T_Result],
        vpreview_tenor250k_nano_video_preview: typing.Callable[[], T_Result],
        vpreview_tenor100k_preview_mp4: typing.Callable[[], T_Result],
        vpreview_tenor250k_mp4: typing.Callable[[], T_Result],
        vpreview_tenor250k_mp4av: typing.Callable[[], T_Result],
        vpreview_tenor160k_tiny_mp4: typing.Callable[[], T_Result],
        vpreview_tenor75k_nano_mp4: typing.Callable[[], T_Result],
        vpreview_tenor50k_fixed100p_mp4: typing.Callable[[], T_Result],
        vpreview_tenor100k_fixed200p_mp4: typing.Callable[[], T_Result],
        vpreview_tenor50k_fixed100w_mp4: typing.Callable[[], T_Result],
        vpreview_tenor100k_fixed200w_mp4: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE8K:
            return vpreview_type8k()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE30K:
            return vpreview_type30k()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE90K:
            return vpreview_type90k()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE300K24FPS:
            return vpreview_type300k24fps()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE_VERTICAL30K:
            return vpreview_type_vertical30k()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE_VERTICAL90K:
            return vpreview_type_vertical90k()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE540K_ORIGINAL_HQ_LICENSED:
            return vpreview_type540k_original_hq_licensed()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE90K_SPORT_HIGHLIGHT:
            return vpreview_type90k_sport_highlight()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE_VIDEO_ANSWER300K15SEC:
            return vpreview_type_video_answer300k15sec()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TYPE_VIDEO_ANSWER300K6SEC:
            return vpreview_type_video_answer300k6sec()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR250K_PREVIEW:
            return vpreview_tenor250k_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR100K_OPTIMIZED_PREVIEW:
            return vpreview_tenor100k_optimized_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR30K_OPTIMIZED_THUMBNAIL_PREVIEW:
            return vpreview_tenor30k_optimized_thumbnail_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR45K_OPTIMIZED90P_PREVIEW:
            return vpreview_tenor45k_optimized90p_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR50K_OPTIMIZED100P_PREVIEW:
            return vpreview_tenor50k_optimized100p_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR100K_OPTIMIZED200P_PREVIEW:
            return vpreview_tenor100k_optimized200p_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR50K_OPTIMIZED100W_PREVIEW:
            return vpreview_tenor50k_optimized100w_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR100K_OPTIMIZED200W_PREVIEW:
            return vpreview_tenor100k_optimized200w_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR250K_MEDIUM_PREVIEW:
            return vpreview_tenor250k_medium_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR250K_TINY_VIDEO_PREVIEW:
            return vpreview_tenor250k_tiny_video_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR250K_NANO_VIDEO_PREVIEW:
            return vpreview_tenor250k_nano_video_preview()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR100K_PREVIEW_MP4:
            return vpreview_tenor100k_preview_mp4()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR250K_MP4:
            return vpreview_tenor250k_mp4()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR250K_MP4AV:
            return vpreview_tenor250k_mp4av()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR160K_TINY_MP4:
            return vpreview_tenor160k_tiny_mp4()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR75K_NANO_MP4:
            return vpreview_tenor75k_nano_mp4()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR50K_FIXED100P_MP4:
            return vpreview_tenor50k_fixed100p_mp4()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR100K_FIXED200P_MP4:
            return vpreview_tenor100k_fixed200p_mp4()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR50K_FIXED100W_MP4:
            return vpreview_tenor50k_fixed100w_mp4()
        if self is ImageBaseVideoPreviewMetadataType.VPREVIEW_TENOR100K_FIXED200W_MP4:
            return vpreview_tenor100k_fixed200w_mp4()
