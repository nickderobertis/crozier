

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingConverterRedirectParamsType(enum.StrEnum):
    PERMANENT = "PERMANENT"
    TEMPORARY = "TEMPORARY"
    WIKIPEDIA_DEPRECATED = "WIKIPEDIA_DEPRECATED"
    JAVASCRIPT = "JAVASCRIPT"
    META = "META"
    SINGLE_FRAME = "SINGLE_FRAME"
    CRYPTO301 = "CRYPTO301"
    LINK_REL_CANONICAL = "LINK_REL_CANONICAL"
    SINGLE_IFRAME = "SINGLE_IFRAME"
    WEBKIT = "WEBKIT"
    META_FRAGMENT = "META_FRAGMENT"
    SINGLE_CHOICE300 = "SINGLE_CHOICE_300"
    SINGLE_PAGE = "SINGLE_PAGE"
    DATAFILE = "DATAFILE"
    HTTP_REFRESH = "HTTP_REFRESH"
    HTTP_POST = "HTTP_POST"
    HTML5HISTORY_API = "HTML5_HISTORY_API"
    AJAX_CRAWLING = "AJAX_CRAWLING"

    def visit(
        self,
        permanent: typing.Callable[[], T_Result],
        temporary: typing.Callable[[], T_Result],
        wikipedia_deprecated: typing.Callable[[], T_Result],
        javascript: typing.Callable[[], T_Result],
        meta: typing.Callable[[], T_Result],
        single_frame: typing.Callable[[], T_Result],
        crypto301: typing.Callable[[], T_Result],
        link_rel_canonical: typing.Callable[[], T_Result],
        single_iframe: typing.Callable[[], T_Result],
        webkit: typing.Callable[[], T_Result],
        meta_fragment: typing.Callable[[], T_Result],
        single_choice300: typing.Callable[[], T_Result],
        single_page: typing.Callable[[], T_Result],
        datafile: typing.Callable[[], T_Result],
        http_refresh: typing.Callable[[], T_Result],
        http_post: typing.Callable[[], T_Result],
        html5history_api: typing.Callable[[], T_Result],
        ajax_crawling: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingConverterRedirectParamsType.PERMANENT:
            return permanent()
        if self is IndexingConverterRedirectParamsType.TEMPORARY:
            return temporary()
        if self is IndexingConverterRedirectParamsType.WIKIPEDIA_DEPRECATED:
            return wikipedia_deprecated()
        if self is IndexingConverterRedirectParamsType.JAVASCRIPT:
            return javascript()
        if self is IndexingConverterRedirectParamsType.META:
            return meta()
        if self is IndexingConverterRedirectParamsType.SINGLE_FRAME:
            return single_frame()
        if self is IndexingConverterRedirectParamsType.CRYPTO301:
            return crypto301()
        if self is IndexingConverterRedirectParamsType.LINK_REL_CANONICAL:
            return link_rel_canonical()
        if self is IndexingConverterRedirectParamsType.SINGLE_IFRAME:
            return single_iframe()
        if self is IndexingConverterRedirectParamsType.WEBKIT:
            return webkit()
        if self is IndexingConverterRedirectParamsType.META_FRAGMENT:
            return meta_fragment()
        if self is IndexingConverterRedirectParamsType.SINGLE_CHOICE300:
            return single_choice300()
        if self is IndexingConverterRedirectParamsType.SINGLE_PAGE:
            return single_page()
        if self is IndexingConverterRedirectParamsType.DATAFILE:
            return datafile()
        if self is IndexingConverterRedirectParamsType.HTTP_REFRESH:
            return http_refresh()
        if self is IndexingConverterRedirectParamsType.HTTP_POST:
            return http_post()
        if self is IndexingConverterRedirectParamsType.HTML5HISTORY_API:
            return html5history_api()
        if self is IndexingConverterRedirectParamsType.AJAX_CRAWLING:
            return ajax_crawling()
