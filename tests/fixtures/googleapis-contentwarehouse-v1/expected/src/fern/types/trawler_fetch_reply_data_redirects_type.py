

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchReplyDataRedirectsType(enum.StrEnum):
    """
    URL and redirect type
    """

    REDIRECT_NONE = "REDIRECT_NONE"
    REDIRECT_EMPTY = "REDIRECT_EMPTY"
    REDIRECT_TOO_LONG = "REDIRECT_TOO_LONG"
    REDIRECT_PERMANENT = "REDIRECT_PERMANENT"
    REDIRECT_TEMPORARILY = "REDIRECT_TEMPORARILY"
    REDIRECT_META = "REDIRECT_META"
    REDIRECT_BAD_URL = "REDIRECT_BAD_URL"
    REDIRECT_HTTP_REFRESH = "REDIRECT_HTTP_REFRESH"
    REDIRECT_SCRIPT = "REDIRECT_SCRIPT"
    REDIRECT_CUSTOM = "REDIRECT_CUSTOM"
    REDIRECT_META_FRAGMENT = "REDIRECT_META_FRAGMENT"
    NUM_REDIRECT_TYPES = "NUM_REDIRECT_TYPES"

    def visit(
        self,
        redirect_none: typing.Callable[[], T_Result],
        redirect_empty: typing.Callable[[], T_Result],
        redirect_too_long: typing.Callable[[], T_Result],
        redirect_permanent: typing.Callable[[], T_Result],
        redirect_temporarily: typing.Callable[[], T_Result],
        redirect_meta: typing.Callable[[], T_Result],
        redirect_bad_url: typing.Callable[[], T_Result],
        redirect_http_refresh: typing.Callable[[], T_Result],
        redirect_script: typing.Callable[[], T_Result],
        redirect_custom: typing.Callable[[], T_Result],
        redirect_meta_fragment: typing.Callable[[], T_Result],
        num_redirect_types: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_NONE:
            return redirect_none()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_EMPTY:
            return redirect_empty()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_TOO_LONG:
            return redirect_too_long()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_PERMANENT:
            return redirect_permanent()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_TEMPORARILY:
            return redirect_temporarily()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_META:
            return redirect_meta()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_BAD_URL:
            return redirect_bad_url()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_HTTP_REFRESH:
            return redirect_http_refresh()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_SCRIPT:
            return redirect_script()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_CUSTOM:
            return redirect_custom()
        if self is TrawlerFetchReplyDataRedirectsType.REDIRECT_META_FRAGMENT:
            return redirect_meta_fragment()
        if self is TrawlerFetchReplyDataRedirectsType.NUM_REDIRECT_TYPES:
            return num_redirect_types()
