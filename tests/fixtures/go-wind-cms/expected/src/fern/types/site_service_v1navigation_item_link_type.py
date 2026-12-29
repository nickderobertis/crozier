

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SiteServiceV1NavigationItemLinkType(enum.StrEnum):
    """
    链接类型
    """

    LINK_TYPE_UNSPECIFIED = "LINK_TYPE_UNSPECIFIED"
    LINK_TYPE_CUSTOM = "LINK_TYPE_CUSTOM"
    LINK_TYPE_POST = "LINK_TYPE_POST"
    LINK_TYPE_PAGE = "LINK_TYPE_PAGE"
    LINK_TYPE_CATEGORY = "LINK_TYPE_CATEGORY"
    LINK_TYPE_EXTERNAL = "LINK_TYPE_EXTERNAL"

    def visit(
        self,
        link_type_unspecified: typing.Callable[[], T_Result],
        link_type_custom: typing.Callable[[], T_Result],
        link_type_post: typing.Callable[[], T_Result],
        link_type_page: typing.Callable[[], T_Result],
        link_type_category: typing.Callable[[], T_Result],
        link_type_external: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SiteServiceV1NavigationItemLinkType.LINK_TYPE_UNSPECIFIED:
            return link_type_unspecified()
        if self is SiteServiceV1NavigationItemLinkType.LINK_TYPE_CUSTOM:
            return link_type_custom()
        if self is SiteServiceV1NavigationItemLinkType.LINK_TYPE_POST:
            return link_type_post()
        if self is SiteServiceV1NavigationItemLinkType.LINK_TYPE_PAGE:
            return link_type_page()
        if self is SiteServiceV1NavigationItemLinkType.LINK_TYPE_CATEGORY:
            return link_type_category()
        if self is SiteServiceV1NavigationItemLinkType.LINK_TYPE_EXTERNAL:
            return link_type_external()
