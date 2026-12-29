

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingDocjoinerServingTimeClusterIdReason(enum.StrEnum):
    """
    The reason why this document is clustered into this cluster.
    """

    UNKNOWN = "UNKNOWN"
    LINK_REL_NEXT_PREVIOUS = "LINK_REL_NEXT_PREVIOUS"
    PAGE_PARAMETER_INFO = "PAGE_PARAMETER_INFO"
    DEPRECATED_DO_NOT_USE_LANGUAGE_REGION_VARIATION = "DEPRECATED_DO_NOT_USE_LANGUAGE_REGION_VARIATION"
    SITE_DUP = "SITE_DUP"
    FLIPPED_CANONICAL = "FLIPPED_CANONICAL"
    MOBILE_REDIRECTION_DUP = "MOBILE_REDIRECTION_DUP"
    BROKEN_REL_CANONICAL = "BROKEN_REL_CANONICAL"
    ROBOTED_SAME_HOST = "ROBOTED_SAME_HOST"
    DEPRECATED_DO_NOT_USE_SAME_PRE_RENDER_CHECKSUM = "DEPRECATED_DO_NOT_USE_SAME_PRE_RENDER_CHECKSUM"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        link_rel_next_previous: typing.Callable[[], T_Result],
        page_parameter_info: typing.Callable[[], T_Result],
        deprecated_do_not_use_language_region_variation: typing.Callable[[], T_Result],
        site_dup: typing.Callable[[], T_Result],
        flipped_canonical: typing.Callable[[], T_Result],
        mobile_redirection_dup: typing.Callable[[], T_Result],
        broken_rel_canonical: typing.Callable[[], T_Result],
        roboted_same_host: typing.Callable[[], T_Result],
        deprecated_do_not_use_same_pre_render_checksum: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingDocjoinerServingTimeClusterIdReason.UNKNOWN:
            return unknown()
        if self is IndexingDocjoinerServingTimeClusterIdReason.LINK_REL_NEXT_PREVIOUS:
            return link_rel_next_previous()
        if self is IndexingDocjoinerServingTimeClusterIdReason.PAGE_PARAMETER_INFO:
            return page_parameter_info()
        if self is IndexingDocjoinerServingTimeClusterIdReason.DEPRECATED_DO_NOT_USE_LANGUAGE_REGION_VARIATION:
            return deprecated_do_not_use_language_region_variation()
        if self is IndexingDocjoinerServingTimeClusterIdReason.SITE_DUP:
            return site_dup()
        if self is IndexingDocjoinerServingTimeClusterIdReason.FLIPPED_CANONICAL:
            return flipped_canonical()
        if self is IndexingDocjoinerServingTimeClusterIdReason.MOBILE_REDIRECTION_DUP:
            return mobile_redirection_dup()
        if self is IndexingDocjoinerServingTimeClusterIdReason.BROKEN_REL_CANONICAL:
            return broken_rel_canonical()
        if self is IndexingDocjoinerServingTimeClusterIdReason.ROBOTED_SAME_HOST:
            return roboted_same_host()
        if self is IndexingDocjoinerServingTimeClusterIdReason.DEPRECATED_DO_NOT_USE_SAME_PRE_RENDER_CHECKSUM:
            return deprecated_do_not_use_same_pre_render_checksum()
