

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchReplyDataRedirectsHopReuseInfo(enum.StrEnum):
    """
    trawler::ReuseInfo with status of IMS/IMF/cache query, for this hop.
    """

    RUI_NONE = "RUI_NONE"
    RUI_IMS_CACHE_CURRENT = "RUI_IMS_CACHE_CURRENT"
    RUI_IMS_NOT_MODIFIED = "RUI_IMS_NOT_MODIFIED"
    RUI_IMS_CHANGED = "RUI_IMS_CHANGED"
    RUI_IMF_NOCACHE = "RUI_IMF_NOCACHE"
    RUI_IMF_CACHE_CURRENT = "RUI_IMF_CACHE_CURRENT"
    RUI_IMF_HIT = "RUI_IMF_HIT"
    RUI_IMF_CHANGED = "RUI_IMF_CHANGED"
    RUI_IMF_POST_HIT_ERROR = "RUI_IMF_POST_HIT_ERROR"
    RUI_CACHE_CURRENT = "RUI_CACHE_CURRENT"
    RUI_CACHE_EXPIRED = "RUI_CACHE_EXPIRED"
    RUI_CACHE_NOCACHE = "RUI_CACHE_NOCACHE"
    RUI_CACHE_UNUSABLE = "RUI_CACHE_UNUSABLE"
    RUI_IMF_UNUSABLE = "RUI_IMF_UNUSABLE"
    NUM_REUSE_INFO_VALS = "NUM_REUSE_INFO_VALS"

    def visit(
        self,
        rui_none: typing.Callable[[], T_Result],
        rui_ims_cache_current: typing.Callable[[], T_Result],
        rui_ims_not_modified: typing.Callable[[], T_Result],
        rui_ims_changed: typing.Callable[[], T_Result],
        rui_imf_nocache: typing.Callable[[], T_Result],
        rui_imf_cache_current: typing.Callable[[], T_Result],
        rui_imf_hit: typing.Callable[[], T_Result],
        rui_imf_changed: typing.Callable[[], T_Result],
        rui_imf_post_hit_error: typing.Callable[[], T_Result],
        rui_cache_current: typing.Callable[[], T_Result],
        rui_cache_expired: typing.Callable[[], T_Result],
        rui_cache_nocache: typing.Callable[[], T_Result],
        rui_cache_unusable: typing.Callable[[], T_Result],
        rui_imf_unusable: typing.Callable[[], T_Result],
        num_reuse_info_vals: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_NONE:
            return rui_none()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_IMS_CACHE_CURRENT:
            return rui_ims_cache_current()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_IMS_NOT_MODIFIED:
            return rui_ims_not_modified()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_IMS_CHANGED:
            return rui_ims_changed()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_IMF_NOCACHE:
            return rui_imf_nocache()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_IMF_CACHE_CURRENT:
            return rui_imf_cache_current()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_IMF_HIT:
            return rui_imf_hit()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_IMF_CHANGED:
            return rui_imf_changed()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_IMF_POST_HIT_ERROR:
            return rui_imf_post_hit_error()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_CACHE_CURRENT:
            return rui_cache_current()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_CACHE_EXPIRED:
            return rui_cache_expired()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_CACHE_NOCACHE:
            return rui_cache_nocache()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_CACHE_UNUSABLE:
            return rui_cache_unusable()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.RUI_IMF_UNUSABLE:
            return rui_imf_unusable()
        if self is TrawlerFetchReplyDataRedirectsHopReuseInfo.NUM_REUSE_INFO_VALS:
            return num_reuse_info_vals()
