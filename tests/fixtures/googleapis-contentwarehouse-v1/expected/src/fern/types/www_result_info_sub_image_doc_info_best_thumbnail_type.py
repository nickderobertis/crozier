

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WwwResultInfoSubImageDocInfoBestThumbnailType(enum.StrEnum):
    """
    The best thumbnail type is either 300K or 50K.
    """

    THUMBNAIL_TYPE_DEFAULT = "THUMBNAIL_TYPE_DEFAULT"
    THUMBNAIL_TYPE_AREA50K = "THUMBNAIL_TYPE_AREA_50K"
    THUMBNAIL_TYPE400 = "THUMBNAIL_TYPE_400"
    THUMBNAIL_TYPE800 = "THUMBNAIL_TYPE_800"
    THUMBNAIL_TYPE_ORIGINAL = "THUMBNAIL_TYPE_ORIGINAL"
    THUMBNAIL_TYPE_ORIGINAL_HQ = "THUMBNAIL_TYPE_ORIGINAL_HQ"
    THUMBNAIL_TYPE_FAVICON16 = "THUMBNAIL_TYPE_FAVICON_16"
    THUMBNAIL_TYPE_FAVICON28 = "THUMBNAIL_TYPE_FAVICON_28"
    THUMBNAIL_TYPE_FAVICON32 = "THUMBNAIL_TYPE_FAVICON_32"
    THUMBNAIL_TYPE_FAVICON64 = "THUMBNAIL_TYPE_FAVICON_64"
    THUMBNAIL_TYPE_FAVICON_ORIGINAL = "THUMBNAIL_TYPE_FAVICON_ORIGINAL"
    THUMBNAIL_TYPE_FAVICON16DARK = "THUMBNAIL_TYPE_FAVICON_16_DARK"
    THUMBNAIL_TYPE_FAVICON28DARK = "THUMBNAIL_TYPE_FAVICON_28_DARK"
    THUMBNAIL_TYPE_FAVICON32DARK = "THUMBNAIL_TYPE_FAVICON_32_DARK"
    THUMBNAIL_TYPE_FAVICON64DARK = "THUMBNAIL_TYPE_FAVICON_64_DARK"
    THUMBNAIL_TYPE_FAVICON_ORIGINAL_DARK = "THUMBNAIL_TYPE_FAVICON_ORIGINAL_DARK"
    THUMBNAIL_TYPE1080 = "THUMBNAIL_TYPE_1080"
    THUMBNAIL_TYPE1600HQ = "THUMBNAIL_TYPE_1600_HQ"
    THUMBNAIL_TYPE_AREA300K = "THUMBNAIL_TYPE_AREA_300K"
    THUMBNAIL_TYPE_AREA50K_ALPHA = "THUMBNAIL_TYPE_AREA_50K_ALPHA"
    THUMBNAIL_TYPE_AREA50K_SYNTHETIC_ALPHA = "THUMBNAIL_TYPE_AREA_50K_SYNTHETIC_ALPHA"
    THUMBNAIL_TYPE_AREA2M = "THUMBNAIL_TYPE_AREA_2M"
    THUMBNAIL_TYPE_AREA2M_METADATA = "THUMBNAIL_TYPE_AREA_2M_METADATA"
    THUMBNAIL_TYPE800ALPHA_WHITE = "THUMBNAIL_TYPE_800_ALPHA_WHITE"
    THUMBNAIL_TYPE_ORIGINAL_ALPHA_WHITE = "THUMBNAIL_TYPE_ORIGINAL_ALPHA_WHITE"
    THUMBNAIL_TYPE_ANIMATED_H144 = "THUMBNAIL_TYPE_ANIMATED_H144"
    THUMBNAIL_TYPE_ORIGINAL_HQ_LICENSED = "THUMBNAIL_TYPE_ORIGINAL_HQ_LICENSED"
    THUMBNAIL_TYPE_TENOR250K_GIF = "THUMBNAIL_TYPE_TENOR_250K_GIF"
    THUMBNAIL_TYPE_TENOR100K_OPTIMIZED_GIF = "THUMBNAIL_TYPE_TENOR_100K_OPTIMIZED_GIF"
    THUMBNAIL_TYPE_TENOR30K_OPTIMIZED_THUMBNAIL_GIF = "THUMBNAIL_TYPE_TENOR_30K_OPTIMIZED_THUMBNAIL_GIF"
    THUMBNAIL_TYPE_TENOR45K_OPTIMIZED90P_GIF = "THUMBNAIL_TYPE_TENOR_45K_OPTIMIZED_90P_GIF"
    THUMBNAIL_TYPE_TENOR50K_OPTIMIZED100P_GIF = "THUMBNAIL_TYPE_TENOR_50K_OPTIMIZED_100P_GIF"
    THUMBNAIL_TYPE_TENOR100K_OPTIMIZED200P_GIF = "THUMBNAIL_TYPE_TENOR_100K_OPTIMIZED_200P_GIF"
    THUMBNAIL_TYPE_TENOR50K_OPTIMIZED100W_GIF = "THUMBNAIL_TYPE_TENOR_50K_OPTIMIZED_100W_GIF"
    THUMBNAIL_TYPE_TENOR100K_OPTIMIZED200W_GIF = "THUMBNAIL_TYPE_TENOR_100K_OPTIMIZED_200W_GIF"
    THUMBNAIL_TYPE_TENOR45K_PREVIEW_GIF = "THUMBNAIL_TYPE_TENOR_45K_PREVIEW_GIF"
    THUMBNAIL_TYPE_TENOR250K_MEDIUM_GIF = "THUMBNAIL_TYPE_TENOR_250K_MEDIUM_GIF"
    THUMBNAIL_TYPE_AREA2M_WEBP = "THUMBNAIL_TYPE_AREA_2M_WEBP"
    THUMBNAIL_TYPE_AREA2M_WEBP_METADATA = "THUMBNAIL_TYPE_AREA_2M_WEBP_METADATA"
    THUMBNAIL_TYPE_AREA2M_AVIF = "THUMBNAIL_TYPE_AREA_2M_AVIF"
    THUMBNAIL_TYPE_AREA2M_AVIF_METADATA = "THUMBNAIL_TYPE_AREA_2M_AVIF_METADATA"
    THUMBNAIL_TYPE_AREA50K_WEBP = "THUMBNAIL_TYPE_AREA_50K_WEBP"
    THUMBNAIL_TYPE_AREA50K_AVIF = "THUMBNAIL_TYPE_AREA_50K_AVIF"
    THUMBNAIL_TYPE_ORIGINAL_HQ_KG = "THUMBNAIL_TYPE_ORIGINAL_HQ_KG"

    def visit(
        self,
        thumbnail_type_default: typing.Callable[[], T_Result],
        thumbnail_type_area50k: typing.Callable[[], T_Result],
        thumbnail_type400: typing.Callable[[], T_Result],
        thumbnail_type800: typing.Callable[[], T_Result],
        thumbnail_type_original: typing.Callable[[], T_Result],
        thumbnail_type_original_hq: typing.Callable[[], T_Result],
        thumbnail_type_favicon16: typing.Callable[[], T_Result],
        thumbnail_type_favicon28: typing.Callable[[], T_Result],
        thumbnail_type_favicon32: typing.Callable[[], T_Result],
        thumbnail_type_favicon64: typing.Callable[[], T_Result],
        thumbnail_type_favicon_original: typing.Callable[[], T_Result],
        thumbnail_type_favicon16dark: typing.Callable[[], T_Result],
        thumbnail_type_favicon28dark: typing.Callable[[], T_Result],
        thumbnail_type_favicon32dark: typing.Callable[[], T_Result],
        thumbnail_type_favicon64dark: typing.Callable[[], T_Result],
        thumbnail_type_favicon_original_dark: typing.Callable[[], T_Result],
        thumbnail_type1080: typing.Callable[[], T_Result],
        thumbnail_type1600hq: typing.Callable[[], T_Result],
        thumbnail_type_area300k: typing.Callable[[], T_Result],
        thumbnail_type_area50k_alpha: typing.Callable[[], T_Result],
        thumbnail_type_area50k_synthetic_alpha: typing.Callable[[], T_Result],
        thumbnail_type_area2m: typing.Callable[[], T_Result],
        thumbnail_type_area2m_metadata: typing.Callable[[], T_Result],
        thumbnail_type800alpha_white: typing.Callable[[], T_Result],
        thumbnail_type_original_alpha_white: typing.Callable[[], T_Result],
        thumbnail_type_animated_h144: typing.Callable[[], T_Result],
        thumbnail_type_original_hq_licensed: typing.Callable[[], T_Result],
        thumbnail_type_tenor250k_gif: typing.Callable[[], T_Result],
        thumbnail_type_tenor100k_optimized_gif: typing.Callable[[], T_Result],
        thumbnail_type_tenor30k_optimized_thumbnail_gif: typing.Callable[[], T_Result],
        thumbnail_type_tenor45k_optimized90p_gif: typing.Callable[[], T_Result],
        thumbnail_type_tenor50k_optimized100p_gif: typing.Callable[[], T_Result],
        thumbnail_type_tenor100k_optimized200p_gif: typing.Callable[[], T_Result],
        thumbnail_type_tenor50k_optimized100w_gif: typing.Callable[[], T_Result],
        thumbnail_type_tenor100k_optimized200w_gif: typing.Callable[[], T_Result],
        thumbnail_type_tenor45k_preview_gif: typing.Callable[[], T_Result],
        thumbnail_type_tenor250k_medium_gif: typing.Callable[[], T_Result],
        thumbnail_type_area2m_webp: typing.Callable[[], T_Result],
        thumbnail_type_area2m_webp_metadata: typing.Callable[[], T_Result],
        thumbnail_type_area2m_avif: typing.Callable[[], T_Result],
        thumbnail_type_area2m_avif_metadata: typing.Callable[[], T_Result],
        thumbnail_type_area50k_webp: typing.Callable[[], T_Result],
        thumbnail_type_area50k_avif: typing.Callable[[], T_Result],
        thumbnail_type_original_hq_kg: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_DEFAULT:
            return thumbnail_type_default()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA50K:
            return thumbnail_type_area50k()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE400:
            return thumbnail_type400()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE800:
            return thumbnail_type800()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_ORIGINAL:
            return thumbnail_type_original()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_ORIGINAL_HQ:
            return thumbnail_type_original_hq()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON16:
            return thumbnail_type_favicon16()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON28:
            return thumbnail_type_favicon28()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON32:
            return thumbnail_type_favicon32()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON64:
            return thumbnail_type_favicon64()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON_ORIGINAL:
            return thumbnail_type_favicon_original()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON16DARK:
            return thumbnail_type_favicon16dark()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON28DARK:
            return thumbnail_type_favicon28dark()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON32DARK:
            return thumbnail_type_favicon32dark()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON64DARK:
            return thumbnail_type_favicon64dark()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_FAVICON_ORIGINAL_DARK:
            return thumbnail_type_favicon_original_dark()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE1080:
            return thumbnail_type1080()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE1600HQ:
            return thumbnail_type1600hq()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA300K:
            return thumbnail_type_area300k()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA50K_ALPHA:
            return thumbnail_type_area50k_alpha()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA50K_SYNTHETIC_ALPHA:
            return thumbnail_type_area50k_synthetic_alpha()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA2M:
            return thumbnail_type_area2m()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA2M_METADATA:
            return thumbnail_type_area2m_metadata()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE800ALPHA_WHITE:
            return thumbnail_type800alpha_white()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_ORIGINAL_ALPHA_WHITE:
            return thumbnail_type_original_alpha_white()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_ANIMATED_H144:
            return thumbnail_type_animated_h144()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_ORIGINAL_HQ_LICENSED:
            return thumbnail_type_original_hq_licensed()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR250K_GIF:
            return thumbnail_type_tenor250k_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR100K_OPTIMIZED_GIF:
            return thumbnail_type_tenor100k_optimized_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR30K_OPTIMIZED_THUMBNAIL_GIF:
            return thumbnail_type_tenor30k_optimized_thumbnail_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR45K_OPTIMIZED90P_GIF:
            return thumbnail_type_tenor45k_optimized90p_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR50K_OPTIMIZED100P_GIF:
            return thumbnail_type_tenor50k_optimized100p_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR100K_OPTIMIZED200P_GIF:
            return thumbnail_type_tenor100k_optimized200p_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR50K_OPTIMIZED100W_GIF:
            return thumbnail_type_tenor50k_optimized100w_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR100K_OPTIMIZED200W_GIF:
            return thumbnail_type_tenor100k_optimized200w_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR45K_PREVIEW_GIF:
            return thumbnail_type_tenor45k_preview_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_TENOR250K_MEDIUM_GIF:
            return thumbnail_type_tenor250k_medium_gif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA2M_WEBP:
            return thumbnail_type_area2m_webp()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA2M_WEBP_METADATA:
            return thumbnail_type_area2m_webp_metadata()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA2M_AVIF:
            return thumbnail_type_area2m_avif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA2M_AVIF_METADATA:
            return thumbnail_type_area2m_avif_metadata()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA50K_WEBP:
            return thumbnail_type_area50k_webp()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_AREA50K_AVIF:
            return thumbnail_type_area50k_avif()
        if self is WwwResultInfoSubImageDocInfoBestThumbnailType.THUMBNAIL_TYPE_ORIGINAL_HQ_KG:
            return thumbnail_type_original_hq_kg()
